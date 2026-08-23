[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet('packed', 'external', 'debug_packed', 'debug_external')]
    [string]$Variant,

    [Parameter(Mandatory = $true)]
    [ValidatePattern('^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$')]
    [string]$Version,

    [string]$OutputDirectory = 'release-assets'
)

$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$versionPath = Join-Path $projectRoot 'resources\version.txt'
$originalVersion = [System.IO.File]::ReadAllText($versionPath)
$utf8WithoutBom = [System.Text.UTF8Encoding]::new($false)

Push-Location $projectRoot

try {
    [System.IO.File]::WriteAllText($versionPath, $Version, $utf8WithoutBom)

    $packed = $Variant -in @('packed', 'debug_packed')
    $debugBuild = $Variant -in @('debug_packed', 'debug_external')
    $executableName = "ReelsMakerPro-$Version`_$Variant"
    $resolvedOutputDirectory = if ([System.IO.Path]::IsPathRooted($OutputDirectory)) {
        $OutputDirectory
    }
    else {
        Join-Path $projectRoot $OutputDirectory
    }
    $resourcesPath = Join-Path $projectRoot 'resources'
    $iconPath = Join-Path $resourcesPath 'icon.ico'
    $workPath = Join-Path $projectRoot "build\$Variant"
    $specPath = Join-Path $projectRoot 'build\spec'
    $entryPoint = Join-Path $projectRoot 'main.py'

    New-Item -ItemType Directory -Path $resolvedOutputDirectory -Force | Out-Null
    New-Item -ItemType Directory -Path $specPath -Force | Out-Null

    $arguments = @(
        '--noconfirm',
        '--clean',
        '--onefile',
        '--name', $executableName,
        '--icon', $iconPath,
        '--add-data', "$resourcesPath;resources",
        '--collect-data', 'whisper',
        '--collect-data', 'g4f',
        '--collect-submodules', 'g4f',
        '--hidden-import', 'torch',
        '--distpath', $resolvedOutputDirectory,
        '--workpath', $workPath,
        '--specpath', $specPath
    )

    if ($debugBuild) {
        $arguments += '--console'
    }
    else {
        $arguments += '--windowed'
    }

    if ($packed) {
        $embeddedTools = @('ffmpeg.exe', 'ffprobe.exe', 'yt-dlp.exe')
        foreach ($tool in $embeddedTools) {
            $toolPath = Join-Path $projectRoot "bin\$tool"
            if (-not (Test-Path -LiteralPath $toolPath -PathType Leaf)) {
                throw "Required packed-build tool is missing: $toolPath"
            }
            $arguments += @('--add-binary', "$toolPath;bin")
        }
    }

    $arguments += $entryPoint
    & python -m PyInstaller @arguments
    if ($LASTEXITCODE -ne 0) {
        throw "PyInstaller failed with exit code $LASTEXITCODE"
    }

    $executablePath = Join-Path $resolvedOutputDirectory "$executableName.exe"
    if (-not (Test-Path -LiteralPath $executablePath -PathType Leaf)) {
        throw "Build output is missing: $executablePath"
    }

    $executable = Get-Item -LiteralPath $executablePath
    if ($executable.Length -lt 1MB) {
        throw "Build output is unexpectedly small: $($executable.Length) bytes"
    }

    $archiveListing = & pyi-archive_viewer --list --brief $executablePath 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "Unable to inspect PyInstaller archive: $executablePath"
    }
    $c10ArchiveEntry = $archiveListing | Where-Object { $_ -match 'torch[\\/]lib[\\/]c10\.dll' } | Select-Object -First 1
    if (-not $c10ArchiveEntry) {
        throw 'PyTorch c10.dll is missing from the packaged application'
    }

    Write-Host "Verified archive entry: $($c10ArchiveEntry.Trim())"
    Write-Host "Built $executablePath ($($executable.Length) bytes)"
}
finally {
    [System.IO.File]::WriteAllText($versionPath, $originalVersion, $utf8WithoutBom)
    Pop-Location
}
