#!/usr/bin/env python3
"""JS calisma zamanini derleyiciye gomer: runtime/js/common/ux_runtime_core.js -> js_runtime_embedded_generated.fbs

  python tools/js_runtime/generate_js_runtime_fbs.py [--root .] [--check] [--force]

Koruma kurallari ve cikis kodlari: tools/maintenance/uxb_embed_guard.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'maintenance'))
from uxb_embed_guard import EmbedTarget, basic_string_lines, main_for  # noqa: E402


def _render(src_lines):
    return (['#ifndef UXB_JS_RUNTIME_EMBEDDED_GENERATED_FBS', '#define UXB_JS_RUNTIME_EMBEDDED_GENERATED_FBS', '',
             "' GENERATED FILE. Source: runtime/js/common/ux_runtime_core.js",
             "' Regenerate with: python tools/js_runtime/generate_js_runtime_fbs.py --root .",
             'Function UXBJsEmbeddedRuntimeText() As String', '    Dim s As String', '    s = ""']
            + basic_string_lines(src_lines) + ['    Return s', 'End Function', '', '#endif', ''])


def targets(root: Path):
    return {'js': EmbedTarget('js', root / 'runtime/js/common/ux_runtime_core.js',
                              root / 'src/codegen/js/runtime/js_runtime_embedded_generated.fbs', _render)}


if __name__ == '__main__':
    sys.exit(main_for(targets, Path('.')))
