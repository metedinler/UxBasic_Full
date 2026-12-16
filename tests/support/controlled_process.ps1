# Shared library-test process boundary: isolated working directory, exit code,
# bounded execution, and complete redirected output. No workspace cleanup.
function Invoke-UxbControlledProcess {
    param([string]$Exe, [string[]]$Arguments, [string]$WorkingDirectory, [int]$TimeoutSec = 240)
    $psi = [Diagnostics.ProcessStartInfo]::new()
    $psi.FileName = $Exe
    if ([IO.Path]::GetExtension($Exe) -ieq '.cmd') {
        # The all-model runner can supply its own temporary batch wrapper.
        if (($Exe + ($Arguments -join '')) -match '[&|<>%^!]') { throw 'Unsafe batch-wrapper argument' }
        $psi.FileName = $env:ComSpec
        $psi.Arguments = '/d /s /c ""' + $Exe + '" ' + (($Arguments | ForEach-Object { '"' + $_ + '"' }) -join ' ') + '"'
    } else {
        # Some host/runtime combinations expose ProcessStartInfo.ArgumentList as
        # null even though the property exists. Keep the runner usable there by
        # falling back to the legacy Arguments string contract.
        $argCollection = $psi.ArgumentList
        if ($null -ne $argCollection) {
            foreach ($arg in @($Arguments)) {
                if ($null -ne $arg) { [void]$argCollection.Add([string]$arg) }
            }
        } else {
            $quoted = foreach ($arg in @($Arguments)) {
                if ($null -eq $arg) { continue }
                $value = [string]$arg
                if ($value.Length -eq 0) { '""'; continue }
                # CommandLineToArgvW-compatible quoting for paths and values.
                '"' + (($value -replace '(\\*)"', '$1$1\"') -replace '(\\+)$', '$1$1') + '"'
            }
            $psi.Arguments = ($quoted -join ' ')
        }
    }
    $psi.WorkingDirectory = $WorkingDirectory
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true
    $psi.UseShellExecute = $false
    $psi.CreateNoWindow = $true
    $watch = [Diagnostics.Stopwatch]::StartNew()
    $process = [Diagnostics.Process]::Start($psi)
    try {
        $stdout = $process.StandardOutput.ReadToEndAsync()
        $stderr = $process.StandardError.ReadToEndAsync()
        $timedOut = -not $process.WaitForExit($TimeoutSec * 1000)
        if ($timedOut) {
            try { $process.Kill($true) } catch { $process.Kill() }
        }
        $process.WaitForExit()
        [pscustomobject]@{
            ExitCode = $process.ExitCode
            TimedOut = $timedOut
            Output = $stdout.Result + "`n" + $stderr.Result
            ElapsedSeconds = [Math]::Round($watch.Elapsed.TotalSeconds, 3)
        }
    } finally { $process.Dispose(); $watch.Stop() }
}

function Remove-UxbOwnedTemporaryDirectory {
    param([string]$Path)
    $tempPrefix = [IO.Path]::GetFullPath([IO.Path]::GetTempPath()).TrimEnd('\', '/') + [IO.Path]::DirectorySeparatorChar
    $target = [IO.Path]::GetFullPath($Path)
    if (-not $target.StartsWith($tempPrefix, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Temporary cleanup outside the system temporary directory: $target"
    }
    if ([IO.Directory]::Exists($target)) { [IO.Directory]::Delete($target, $true) }
}
