"""Local source-map/RAG maintenance. Never launches an AI coding agent."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
from urllib.request import urlopen

ROOT=Path(__file__).resolve().parents[2]
WORKSPACE=ROOT.parent
V4=WORKSPACE/'UxbRAG/UXB_HYBRID_RAG_V4_YORUMLU_JSON'
STATE=ROOT/'reports/knowledge_watch'
SOURCE_ROOTS=('src','include','libsx','compiler','native','runtime_ext')
EXTENSIONS={'.bas','.bi','.fb','.fbs','.uxb','.uxmh','.inc','.c','.cc','.cpp','.cxx','.h','.hh','.hpp','.hxx','.js'}
MIB=1024*1024
DEFAULT_RESERVE_BYTES=512*MIB
DEFAULT_MAPPING_REQUIRED_BYTES=1024*MIB
DEFAULT_CLOUD_REQUIRED_BYTES=1024*MIB
DEFAULT_INDEX_REQUIRED_BYTES=128*MIB

def snapshot():
    hashes={}
    newest=0
    for name in SOURCE_ROOTS:
        for p in (ROOT/name).rglob('*'):
            if not p.is_file() or p.suffix.lower() not in EXTENSIONS:
                continue
            if any(x in {'build','bin','dist','.git','node_modules','__pycache__'} for x in p.parts):
                continue
            hashes[p.relative_to(ROOT).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
            newest=max(newest,p.stat().st_mtime)
    digest=hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest()
    return digest,newest,len(hashes)

def write(state):
    state['heartbeat']=datetime.now(timezone.utc).isoformat()
    temporary=STATE/'state.json.tmp'
    temporary.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8')
    temporary.replace(STATE/'state.json')


def read_state():
    try:
        return json.loads((STATE/'state.json').read_text(encoding='utf-8-sig'))
    except (FileNotFoundError, ValueError):
        return {}


def acquire_watch_lock():
    """Lock byte zero without buffered seek/read-ahead changing its offset."""
    import msvcrt
    lock=(STATE/'watch.lock').open('a+b',buffering=0)
    try:
        lock.seek(0)
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
    except OSError:
        lock.close()
        raise RuntimeError('Knowledge maintenance watcher lock is already held')
    if os.fstat(lock.fileno()).st_size == 0:
        lock.write(b'1')
    return lock

def command(args,log,python=None):
    with (STATE/log).open('a',encoding='utf-8') as out:
        executable=str(python or sys.executable)
        out.write('PYTHON='+executable+'\n'); out.flush()
        p=subprocess.run([executable,'-u',*[str(x) for x in args]],cwd=WORKSPACE,
                         stdout=out,stderr=subprocess.STDOUT,timeout=3600)
    if p.returncode:
        raise RuntimeError(f'{log}: exit {p.returncode}')

def answer_model_loaded():
    """Leave CPU time to interactive answers; indexing resumes after Ollama unloads it."""
    try:
        cfg=json.loads((V4/'config.core.json').read_text(encoding='utf-8-sig'))
        target=cfg['chat_model']
        target=target if ':' in target else target+':latest'
        with urlopen(cfg.get('ollama_base_url','http://127.0.0.1:11434').rstrip('/')+'/api/ps',timeout=3) as response:
            models=json.load(response).get('models',[])
        return any((m.get('name') or m.get('model'))==target for m in models)
    except (OSError,ValueError,KeyError):
        return False


def sha256_pin(value):
    if len(value)!=64 or any(character not in '0123456789abcdefABCDEF' for character in value):
        raise argparse.ArgumentTypeError('expected exactly 64 hexadecimal SHA256 characters')
    return value.lower()


def nonnegative_bytes(value):
    try:
        result=int(value)
    except ValueError:
        raise argparse.ArgumentTypeError('expected a nonnegative byte count')
    if result<0:
        raise argparse.ArgumentTypeError('expected a nonnegative byte count')
    return result


def disk_job_allowed(state,job,target,required_bytes,reserve_bytes):
    """Check the target volume immediately before a child can write to it.

    The required amount is a conservative job estimate, not a quota. The reserve
    belongs to other work (such as the single compiler build) and is never spent.
    A skipped job does not certify its outputs; independent smaller jobs may run.
    """
    requested=Path(target).resolve()
    existing=requested
    while not existing.exists() and existing.parent!=existing:
        existing=existing.parent
    check={'target':str(requested),'volume_probe_path':str(existing),
           'required_bytes':required_bytes,'reserve_bytes':reserve_bytes,
           'total_required_bytes':required_bytes+reserve_bytes,'free_bytes':None}
    try:
        check['free_bytes']=shutil.disk_usage(existing).free
        check['allowed']=check['free_bytes']>=check['total_required_bytes']
        if not check['allowed']: check['reason']='insufficient_free_bytes'
    except OSError as exc:
        check.update(allowed=False,reason='disk_space_unavailable',error=str(exc))
    state.setdefault('disk_checks',{})[job]=check
    if not check['allowed']:
        state.setdefault('disk_waiting_jobs',{})[job]=check
        state['phase']='waiting_for_disk_space'
        write(state)
    return check['allowed']


def rag_storage_target():
    """Probe the configured database volume, not merely the script's volume."""
    config=V4/'config.core.json'
    cfg=json.loads(config.read_text(encoding='utf-8-sig')) if config.is_file() else {}
    target=Path(cfg.get('chroma_path','index/chroma_db_core'))
    return target if target.is_absolute() else V4/target


def cloud_compiler_allowed(state,compiler,binary_pin,source_pin,source_fingerprint,stage='before_cloud'):
    """A pin gates cloud validation only; mapping and RAG remain independent."""
    state.pop('cloud_validation_blocked',None)
    pinned=binary_pin is not None or source_pin is not None
    identity={'mode':'pinned' if pinned else ('unpinned' if compiler else 'not_configured'),
              'compiler':str(compiler) if compiler else None,
              'observed_source_fingerprint':source_fingerprint}
    state['cloud_compiler_identity']=identity
    if not pinned:
        return True
    identity.update(sha256=binary_pin,source_fingerprint=source_pin)
    reason=None
    if not compiler or binary_pin is None or source_pin is None:
        reason='incomplete_compiler_pin'
    else:
        try:
            identity['observed_sha256']=hashlib.sha256(Path(compiler).read_bytes()).hexdigest()
        except OSError:
            reason='compiler_unreadable'
        if reason is None and identity['observed_sha256']!=binary_pin:
            reason='compiler_binary_mismatch'
        if reason is None and source_fingerprint!=source_pin:
            reason='compiler_source_mismatch'
    if reason:
        state['cloud_validation_blocked']={'reason':reason,'stage':stage}
        return False
    return True


def cycle(state,budget,quiet,compiler=None,rag_python=None,compiler_sha256=None,compiler_source_fingerprint=None,
          *,skip_mapping=False,skip_cloud=False,reserve_bytes=DEFAULT_RESERVE_BYTES,
          mapping_required_bytes=DEFAULT_MAPPING_REQUIRED_BYTES,
          cloud_required_bytes=DEFAULT_CLOUD_REQUIRED_BYTES,index_required_bytes=DEFAULT_INDEX_REQUIRED_BYTES):
    digest,newest,count=snapshot()
    # A summary's timestamp does not prove source identity. Only an actual,
    # successful mapping followed by a stable source snapshot may advance it.
    state.pop('error',None)
    state['disk_checks']={}
    state['disk_waiting_jobs']={}
    state['skipped_jobs']=[name for name,skip in (('mapping',skip_mapping),('cloud',skip_cloud)) if skip]
    state.update(pid=os.getpid(),source_fingerprint=digest,source_files=count,
                 automatic_agent_sessions=False,phase='checking')
    if not skip_mapping and digest!=state.get('mapped_source'):
        if time.time()-newest<quiet:
            state['phase']='waiting_for_source_quiet'
        elif disk_job_allowed(state,'mapping',ROOT/'tekdosyaklsoru',mapping_required_bytes,reserve_bytes):
            state['phase']='mapping'; write(state)
            command([V4/'tools/Moduller/paketleyici31.py','-s','2048','-B','-H','-P',
                     '-d',';'.join(str(ROOT/name) for name in SOURCE_ROOTS),
                     '-e',','.join(sorted(EXTENSIONS)),
                     '-m','statik,topolojik,davranissal,cli,kalite,guvenlik,rag,kod,egitim','-j'],'mapping.log')
            after,_,_=snapshot()
            if after==digest:
                state['mapped_source']=digest
            else:
                state['phase']='source_changed_during_mapping'
    # Training artifacts retain their embedded snapshot; new packages are dated separately.
    allowed=cloud_compiler_allowed(state,compiler,compiler_sha256,compiler_source_fingerprint,digest)
    if not skip_cloud and compiler and allowed and state.get('mapped_source')==digest and state.get('cloud_source')!=digest \
            and disk_job_allowed(state,'cloud',ROOT/'tekdosyaklsoru/egitim',cloud_required_bytes,reserve_bytes):
        state['phase']='cloud_training_data'; write(state)
        command([ROOT/'tools/maintenance/uxb_cloud_training.py','--compiler',compiler,
                 '--report-dir',STATE/'cloud_training'],'cloud.log')
        # Do not certify a new source/binary identity if either changed while
        # the bounded child ran. The child's data snapshot has its own checks.
        if compiler_sha256 is not None or compiler_source_fingerprint is not None:
            after,_,after_count=snapshot()
            state.update(source_fingerprint=after,source_files=after_count)
            allowed=cloud_compiler_allowed(state,compiler,compiler_sha256,compiler_source_fingerprint,after,'after_cloud')
        if allowed:
            state['cloud_source']=digest
        write(state)
    # An already trained adapter is never relabelled as trained on newer sources.
    cloud=ROOT/'tekdosyaklsoru/egitim/bulut/source_snapshot.json'
    stale=[]
    if cloud.exists():
        for rel,d in json.loads(cloud.read_text(encoding='utf-8')).items():
            p=WORKSPACE/rel
            if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=d:
                stale.append(rel)
    state['cloud_snapshot_stale_files']=stale
    state['index_budget']=budget
    if answer_model_loaded():
        state['phase']='waiting_for_disk_space' if state['disk_waiting_jobs'] else 'waiting_for_chat_idle'; write(state)
        return
    if not disk_job_allowed(state,'rag_index',rag_storage_target(),index_required_bytes,reserve_bytes):
        return
    state['phase']='rag_indexing'; write(state)
    command([V4/'tools/uxb_chroma_index.py','--config',V4/'config.core.json','--max-chunks',str(budget)],'rag.log',python=rag_python)
    progress=V4/'index/file_manifest_core.json.progress.json'
    state['rag']=json.loads(progress.read_text(encoding='utf-8')) if progress.exists() else {'status':'unknown'}
    completed=datetime.now(timezone.utc).isoformat()
    state['last_index_success']=completed
    if state['disk_waiting_jobs']:
        state['phase']='waiting_for_disk_space'
    else:
        state.update(phase='idle',last_success=completed)
    write(state)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--once',action='store_true')
    parser.add_argument('--interval',type=int,default=60)
    parser.add_argument('--budget',type=int,default=64)
    parser.add_argument('--quiet',type=int,default=120)
    parser.add_argument('--skip-mapping',action='store_true',help='Do not regenerate full maps/packages/raw training data; never advances mapped_source')
    parser.add_argument('--skip-cloud',action='store_true',help='Do not generate cloud training packages; never advances cloud_source')
    parser.add_argument('--reserve-bytes',type=nonnegative_bytes,default=DEFAULT_RESERVE_BYTES,
                        help='Free disk bytes reserved for other work (default 512 MiB)')
    parser.add_argument('--mapping-required-bytes',type=nonnegative_bytes,default=DEFAULT_MAPPING_REQUIRED_BYTES,
                        help='Additional estimated free space required before full mapping (default 1 GiB)')
    parser.add_argument('--cloud-required-bytes',type=nonnegative_bytes,default=DEFAULT_CLOUD_REQUIRED_BYTES,
                        help='Additional estimated free space required before cloud data generation (default 1 GiB)')
    parser.add_argument('--index-required-bytes',type=nonnegative_bytes,default=DEFAULT_INDEX_REQUIRED_BYTES,
                        help='Additional estimated free space required before bounded RAG indexing (default 128 MiB)')
    parser.add_argument('--compiler',type=Path,help='Validated compiler for refreshing cloud training packages')
    parser.add_argument('--compiler-sha256',type=sha256_pin,
                        help='Optional compiler SHA256 pin; requires --compiler-source-fingerprint and --compiler')
    parser.add_argument('--compiler-source-fingerprint',type=sha256_pin,
                        help='Optional source snapshot pin paired with --compiler-sha256')
    parser.add_argument('--rag-python',type=Path,default=os.environ.get('UXB_RAG_PYTHON'),
                        help='Python compatible with the existing Chroma DB; overrides config.chroma_python')
    args=parser.parse_args()
    if (args.compiler_sha256 is None)!=(args.compiler_source_fingerprint is None):
        parser.error('--compiler-sha256 and --compiler-source-fingerprint must be provided together')
    if args.compiler_sha256 is not None and args.compiler is None:
        parser.error('compiler pins require --compiler')
    if args.rag_python is None:
        config=V4/'config.core.json'
        if config.is_file():
            configured=json.loads(config.read_text(encoding='utf-8-sig')).get('chroma_python')
            if configured:
                args.rag_python=Path(configured)
                if not args.rag_python.is_absolute(): args.rag_python=V4/args.rag_python
    # Child tools run from WORKSPACE, while the watcher's CLI is normally used
    # from ROOT. Preserve the caller's path before changing the child's cwd.
    if args.compiler:
        args.compiler=args.compiler.resolve(strict=True)
        if not args.compiler.is_file():
            parser.error('--compiler must name a compiler file')
    if args.rag_python:
        args.rag_python=args.rag_python.resolve(strict=True)
        if not args.rag_python.is_file(): parser.error('--rag-python must name a Python executable')
    STATE.mkdir(parents=True,exist_ok=True)
    # The lock file stays on disk; the OS lock releases when this process exits.
    try: lock=acquire_watch_lock()
    except RuntimeError as exc: raise SystemExit(str(exc))
    try:
        state=read_state()
        state.update(pid=os.getpid(),started_at=datetime.now(timezone.utc).isoformat(),phase='starting')
        write(state)
        while True:
            try: cycle(state,args.budget,args.quiet,args.compiler,args.rag_python,
                       args.compiler_sha256,args.compiler_source_fingerprint,
                       skip_mapping=args.skip_mapping,skip_cloud=args.skip_cloud,reserve_bytes=args.reserve_bytes,
                       mapping_required_bytes=args.mapping_required_bytes,
                       cloud_required_bytes=args.cloud_required_bytes,index_required_bytes=args.index_required_bytes)
            except Exception as exc:
                state.update(phase='failed',error=str(exc)); write(state)
                if args.once: raise
            if args.once: break
            time.sleep(max(10,args.interval))
    finally:
        lock.close()

if __name__=='__main__': main()
