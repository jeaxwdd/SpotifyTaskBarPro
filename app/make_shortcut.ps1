$ws = New-Object -ComObject WScript.Shell
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$rootDir = Split-Path -Parent $scriptDir
$sourceIco = Join-Path $scriptDir "assets\spotify.ico"
$targetBat = Join-Path $rootDir "Setup.bat"

# Copy icon to LocalAppData to avoid Windows non-ASCII / Turkish character path issues
$safeDir = Join-Path $env:LOCALAPPDATA "SpotifyMiniBar"
if (-not (Test-Path $safeDir)) {
    New-Item -ItemType Directory -Path $safeDir -Force | Out-Null
}
$safeIco = Join-Path $safeDir "spotify.ico"
Copy-Item -Path $sourceIco -Destination $safeIco -Force -ErrorAction SilentlyContinue

# Create Desktop shortcut with Spotify icon
$desktop = [Environment]::GetFolderPath("Desktop")
$desktopLnk = Join-Path $desktop "Spotify Mini Bar.lnk"
$s2 = $ws.CreateShortcut($desktopLnk)
$s2.TargetPath = $targetBat
$s2.WorkingDirectory = $rootDir
$s2.IconLocation = "$safeIco,0"
$s2.Description = "Spotify Mini Bar (Alt + N)"
$s2.Save()

# Refresh Windows icon cache
try {
    Add-Type -TypeDefinition @"
    using System;
    using System.Runtime.InteropServices;
    public class ShellNotifier {
        [DllImport("shell32.dll")]
        public static extern void SHChangeNotify(int wEventId, uint uFlags, IntPtr dwItem1, IntPtr dwItem2);
    }
"@
    [ShellNotifier]::SHChangeNotify(0x08000000, 0, [IntPtr]::Zero, [IntPtr]::Zero)
} catch {}

Write-Output "Desktop shortcut created successfully"
