# ============================================================
#  Docker Desktop - "The file cannot be accessed by the system"
#  Sahipsiz AF_UNIX soketlerini temizler.
#
#  ONEMLI: Bu betigi Claude uygulamasinin ICINDEN DEGIL,
#  normal bir PowerShell penceresinden calistir.
#  (Baslat > "Windows PowerShell" > sag tik > Yonetici olarak calistir)
# ============================================================

Write-Host "== Docker surecleri kapatiliyor ==" -ForegroundColor Cyan
Get-Process -Name "Docker Desktop","com.docker.backend","com.docker.build","com.docker.dev-envs" `
    -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 5

$stamp = Get-Date -Format "yyyyMMdd-HHmmss"

# Soketleri barindiran dizinler. Dosyalar silinemedigi icin
# dizinin kendisini kenara aliyoruz; Docker temizini yeniden olusturur.
$dirs = @(
    "$env:LOCALAPPDATA\Docker\run",
    "$env:LOCALAPPDATA\docker-secrets-engine"
)

foreach ($d in $dirs) {
    if (-not (Test-Path -LiteralPath $d)) { Write-Host "yok, atlandi : $d"; continue }
    $yeni = (Split-Path $d -Leaf) + ".broken-$stamp"
    try {
        Rename-Item -LiteralPath $d -NewName $yeni -ErrorAction Stop
        Write-Host "kenara alindi: $d  ->  $yeni" -ForegroundColor Green
    } catch {
        Write-Host "BASARISIZ    : $d  ->  $($_.Exception.Message)" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "== Docker Desktop baslatiliyor ==" -ForegroundColor Cyan
$exe = "C:\Program Files\Docker\Docker\Docker Desktop.exe"
if (-not (Test-Path $exe)) { Write-Host "Docker Desktop.exe bulunamadi: $exe" -ForegroundColor Red; return }
Start-Process -FilePath $exe

for ($i = 1; $i -le 40; $i++) {
    Start-Sleep -Seconds 6
    $sv = & docker info --format '{{.ServerVersion}}' 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "BASARILI - Docker motoru calisiyor (Server $sv)" -ForegroundColor Green
        return
    }
    if ($i % 3 -eq 0) { Write-Host "  bekleniyor... ($i)" }
}

Write-Host ""
Write-Host "Motor gelmedi. Son backend hatasi:" -ForegroundColor Red
$err = "$env:LOCALAPPDATA\Docker\backend.error.json"
if (Test-Path $err) { Get-Content $err -Raw }
