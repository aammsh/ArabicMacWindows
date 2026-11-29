# Installs the "Arabic (Mac)" keyboard layout on Windows (x64 / AMD / Intel, ARM64, 32-bit).
$ErrorActionPreference = 'Stop'
$id = [Security.Principal.WindowsIdentity]::GetCurrent()
if (-not (New-Object Security.Principal.WindowsPrincipal $id).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Start-Process powershell.exe -Verb RunAs -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`""
    exit
}
$here = Split-Path -Parent $PSCommandPath
$dll  = 'kbdarmac.dll'
$name = 'Arabic (Mac)'
$lang = '0401'

# Native OS architecture (reliable even from an emulated or 32-bit PowerShell)
$arch = (Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Environment').PROCESSOR_ARCHITECTURE
switch ($arch) {
    'AMD64' { $native = 'x64' }
    'ARM64' { $native = 'arm64' }
    'x86'   { $native = 'x86' }
    default { throw "Unsupported processor architecture: $arch" }
}
Write-Host "Processor architecture: $arch -> using bin\$native"

$win = $env:SystemRoot
$sys32 = Join-Path $win 'System32'
if ([Environment]::Is64BitOperatingSystem -and -not [Environment]::Is64BitProcess) { $sys32 = Join-Path $win 'Sysnative' }
Copy-Item (Join-Path $here "bin\$native\$dll") (Join-Path $sys32 $dll) -Force
$wow = Join-Path $win 'SysWOW64'
if (Test-Path $wow) { Copy-Item (Join-Path $here "bin\wow64\$dll") (Join-Path $wow $dll) -Force }
Write-Host "Copied $dll"

# Registry entry
$root = 'HKLM:\SYSTEM\CurrentControlSet\Control\Keyboard Layouts'
$klid = $null; $ids = @()
foreach ($k in Get-ChildItem $root) {
    $p = Get-ItemProperty $k.PSPath
    if ($p.'Layout File' -ieq $dll) { $klid = $k.PSChildName }
    if ($p.'Layout Id') { $ids += [Convert]::ToInt32($p.'Layout Id', 16) }
}
if (-not $klid) {
    for ($i = 0; $i -lt 0x1000; $i++) {
        $cand = ('a{0:x3}{1}' -f $i, $lang)
        if (-not (Test-Path "$root\$cand")) { $klid = $cand; break }
    }
    $max = 0; foreach ($n in $ids) { if ($n -gt $max) { $max = $n } }
    $layoutId = '{0:x4}' -f [int]($max + 1)
    New-Item -Path "$root\$klid" | Out-Null
    New-ItemProperty -Path "$root\$klid" -Name 'Layout Id' -Value $layoutId -PropertyType String | Out-Null
}
Set-ItemProperty -Path "$root\$klid" -Name 'Layout File' -Value $dll
Set-ItemProperty -Path "$root\$klid" -Name 'Layout Text' -Value $name
New-ItemProperty -Path "$root\$klid" -Name 'Layout Display Name' -Value "@%SystemRoot%\system32\$dll,-1000" -PropertyType ExpandString -Force | Out-Null
Write-Host "Registered layout $klid"

# Add to the current user's input methods
try {
    $tip = ('{0}:{1}' -f $lang, $klid).ToUpper()
    $list = Get-WinUserLanguageList
    $ar = $list | Where-Object { $_.LanguageTag -like 'ar*' } | Select-Object -First 1
    if (-not $ar) { $list.Add('ar-SA'); $ar = $list | Where-Object { $_.LanguageTag -like 'ar*' } | Select-Object -First 1 }
    if ($ar.InputMethodTips -notcontains $tip) { $ar.InputMethodTips.Add($tip) }
    Set-WinUserLanguageList $list -Force
    Write-Host "Added '$name' to language $($ar.LanguageTag)"
} catch {
    Write-Warning "Could not add it to the language list automatically. Add it from Settings > Time & language > Language & region > Arabic > Keyboards."
}
Write-Host ""
Write-Host "Done. Sign out and back in (or restart), then switch with Win+Space." -ForegroundColor Green
Read-Host "Press Enter to close"
