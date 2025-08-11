#!/bin/bash

# Script de deployment para Actor Model Serverless
# Autor: Student
# Fecha: $(date)

set -e

echo "🚀 Iniciando deployment de Actor Model Serverless..."

# Verificar que AWS CLI esté configurado
if ! aws sts get-caller-identity &> /dev/null; then
    echo "❌ Error: AWS CLI no está configurado. Ejecuta 'aws configure' primero."
    exit 1
fi

# Verificar que Serverless Framework esté instalado
if ! command -v serverless &> /dev/null; then
    echo "❌ Error: Serverless Framework no está instalado. Ejecuta 'npm install -g serverless'."
    exit 1
fi

# Instalar dependencias de Node.js
echo "📦 Instalando dependencias de Node.js..."
npm install

# Instalar dependencias de Python
echo "🐍 Instalando dependencias de Python..."
pip install -r requirements.txt

# Crear directorio de build si no existe
mkdir -p build

# Limpiar build anterior
echo "🧹 Limpiando build anterior..."
rm -rf build/*

# Copiar archivos necesarios
echo "📁 Copiando archivos..."
cp -r src build/
cp lambda_function.py build/
cp requirements.txt build/

# Deploy a AWS
echo "☁️ Desplegando a AWS Lambda..."
cd build
serverless deploy --verbose

echo "✅ Deployment completado exitosamente!"
echo "🌐 URL de la API: $(serverless info --verbose | grep 'endpoints:' -A 5 | grep 'https://')"

# Mostrar información del deployment
echo "📊 Información del deployment:"
serverless info --verbose

echo "🎉 ¡Actor Model Serverless está listo para usar!"
