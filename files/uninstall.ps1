# Removes the "Arabic (Mac)" keyboard layout.
$ErrorActionPreference = 'Continue'
$id = [Security.Principal.WindowsIdentity]::GetCurrent()
if (-not (New-Object Security.Principal.WindowsPrincipal $id).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Start-Process powershell.exe -Verb RunAs -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`""
    exit
}
$dll = 'kbdarmac.dll'
$root = 'HKLM:\SYSTEM\CurrentControlSet\Control\Keyboard Layouts'
$klids = @(Get-ChildItem $root | Where-Object { (Get-ItemProperty $_.PSPath).'Layout File' -ieq $dll } | ForEach-Object { $_.PSChildName })
if ($klids.Count -gt 0) {
    $list = Get-WinUserLanguageList
    foreach ($l in $list) {
        foreach ($k in $klids) { $t = ('{0}:{1}' -f $k.Substring(4), $k).ToUpper(); [void]$l.InputMethodTips.Remove($t) }
    }
    Set-WinUserLanguageList $list -Force
    foreach ($k in $klids) { Remove-Item "$root\$k" -Recurse -Force; Write-Host "Removed registry entry $k" }
}
$win = $env:SystemRoot
$sys32 = Join-Path $win 'System32'
if ([Environment]::Is64BitOperatingSystem -and -not [Environment]::Is64BitProcess) { $sys32 = Join-Path $win 'Sysnative' }
foreach ($f in @((Join-Path $sys32 $dll), (Join-Path $win "SysWOW64\$dll"))) {
    if (Test-Path $f) {
        try { Remove-Item $f -Force; Write-Host "Deleted $f" }
        catch { Write-Warning "$f is in use. Restart Windows and run uninstall again to delete it." }
    }
}
Write-Host "Done. Sign out and back in to finish." -ForegroundColor Green
Read-Host "Press Enter to close"
