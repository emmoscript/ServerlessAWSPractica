# Script de deployment para Actor Model Serverless (Windows)
# Autor: Student
# Fecha: $(Get-Date)

Write-Host "🚀 Iniciando deployment de Actor Model Serverless..." -ForegroundColor Green

# Verificar que AWS CLI esté configurado
try {
    $awsIdentity = aws sts get-caller-identity 2>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Error: AWS CLI no está configurado. Ejecuta 'aws configure' primero." -ForegroundColor Red
        exit 1
    }
    Write-Host "✅ AWS CLI configurado correctamente" -ForegroundColor Green
} catch {
    Write-Host "❌ Error: AWS CLI no está configurado. Ejecuta 'aws configure' primero." -ForegroundColor Red
    exit 1
}

# Verificar que Serverless Framework esté instalado
try {
    $serverlessVersion = serverless --version 2>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Error: Serverless Framework no está instalado. Ejecuta 'npm install -g serverless'." -ForegroundColor Red
        exit 1
    }
    Write-Host "✅ Serverless Framework instalado: $serverlessVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Error: Serverless Framework no está instalado. Ejecuta 'npm install -g serverless'." -ForegroundColor Red
    exit 1
}

# Instalar dependencias de Node.js
Write-Host "📦 Instalando dependencias de Node.js..." -ForegroundColor Yellow
npm install
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Error instalando dependencias de Node.js" -ForegroundColor Red
    exit 1
}

# Instalar dependencias de Python
Write-Host "🐍 Instalando dependencias de Python..." -ForegroundColor Yellow
pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Error instalando dependencias de Python" -ForegroundColor Red
    exit 1
}

# Crear directorio de build si no existe
if (!(Test-Path "build")) {
    New-Item -ItemType Directory -Path "build"
}

# Limpiar build anterior
Write-Host "🧹 Limpiando build anterior..." -ForegroundColor Yellow
if (Test-Path "build") {
    Remove-Item -Path "build\*" -Recurse -Force
}

# Copiar archivos necesarios
Write-Host "📁 Copiando archivos..." -ForegroundColor Yellow
Copy-Item -Path "src" -Destination "build\" -Recurse
Copy-Item -Path "lambda_function.py" -Destination "build\"
Copy-Item -Path "requirements.txt" -Destination "build\"
Copy-Item -Path "serverless.yml" -Destination "build\"
Copy-Item -Path "package.json" -Destination "build\"

# Deploy a AWS
Write-Host "☁️ Desplegando a AWS Lambda..." -ForegroundColor Yellow
Set-Location build
serverless deploy --verbose

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Error en el deployment" -ForegroundColor Red
    Set-Location ..
    exit 1
}

Write-Host "✅ Deployment completado exitosamente!" -ForegroundColor Green

# Obtener URL de la API
Write-Host "🌐 Obteniendo URL de la API..." -ForegroundColor Yellow
$serverlessInfo = serverless info --verbose
$apiUrl = $serverlessInfo | Select-String "https://" | Select-Object -First 1
if ($apiUrl) {
    Write-Host "🌐 URL de la API: $($apiUrl.Line.Trim())" -ForegroundColor Cyan
}

# Mostrar información del deployment
Write-Host "📊 Información del deployment:" -ForegroundColor Yellow
serverless info --verbose

Set-Location ..

Write-Host "🎉 ¡Actor Model Serverless está listo para usar!" -ForegroundColor Green
Write-Host "📝 Próximos pasos:" -ForegroundColor Cyan
Write-Host "   1. Prueba la API con: curl $apiUrl/health" -ForegroundColor White
Write-Host "   2. Ve a la documentación: $apiUrl/docs" -ForegroundColor White
Write-Host "   3. Ejecuta el demo: curl -X POST $apiUrl/demo/failure-test" -ForegroundColor White
