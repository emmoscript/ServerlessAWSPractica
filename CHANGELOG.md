# 📋 Changelog

Todos los cambios notables en este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Nuevas funcionalidades que serán añadidas en la próxima versión

### Changed
- Cambios en funcionalidades existentes

### Deprecated
- Funcionalidades que serán removidas en futuras versiones

### Removed
- Funcionalidades removidas

### Fixed
- Correcciones de bugs

### Security
- Mejoras de seguridad

## [1.0.0] - 2024-08-10

### Added
- 🎭 **Implementación completa del Modelo de Actores**
  - SupervisorActor para gestión y supervisión de workers
  - WorkerActor para procesamiento de tareas específicas
  - Sistema de comunicación asíncrona entre actores
  - Patrones de supervisión con reinicio automático

- 🚀 **Arquitectura Serverless**
  - Despliegue en AWS Lambda con API Gateway
  - FastAPI como framework web
  - Mangum como adaptador ASGI
  - Configuración con Serverless Framework

- 📡 **API REST Completa**
  - Endpoint para procesar tareas individuales (`POST /task`)
  - Endpoint para procesar tareas en lote (`POST /tasks/batch`)
  - Endpoint de health check (`GET /health`)
  - Endpoint de estado del sistema (`GET /status`)
  - Endpoint de configuración (`POST /config/failure-probability`)

- 🧮 **Tipos de Tareas Soportadas**
  - **Suma**: Procesamiento de listas de números
  - **String Process**: Conversión a mayúsculas y metadatos
  - **Multiplicación**: Multiplicación de pares de números

- 🛡️ **Tolerancia a Fallos**
  - Sistema de reinicio automático de workers
  - Límite configurable de reintentos (máximo 3)
  - Probabilidad de fallos configurable para testing
  - Monitoreo de salud de workers

- 📊 **Monitoreo y Logging**
  - Logs detallados en CloudWatch
  - Métricas de rendimiento
  - Contadores de tareas procesadas y fallidas
  - Estado de workers en tiempo real

- 🧪 **Testing y Demostración**
  - Script de demostración completo (`scripts/demo_operations.py`)
  - Pruebas de funcionalidad básica
  - Validación de endpoints
  - Testing de tolerancia a fallos

- 📚 **Documentación Completa**
  - README.md con guías de instalación y uso
  - Documentación de API con Swagger UI
  - Guías de contribución
  - Explicación línea por línea del código

### Changed
- N/A (primera versión)

### Deprecated
- N/A (primera versión)

### Removed
- N/A (primera versión)

### Fixed
- N/A (primera versión)

### Security
- Configuración de CORS para seguridad web
- Validación de entrada con Pydantic
- Manejo seguro de errores sin exposición de información sensible

## [0.1.0] - 2024-08-09

### Added
- 🏗️ **Estructura inicial del proyecto**
  - Configuración básica de Serverless Framework
  - Estructura de directorios
  - Dependencias iniciales

- 🔧 **Configuración de desarrollo**
  - Entorno virtual Python
  - Dependencias Node.js
  - Configuración AWS CLI

---

## 📝 Notas de Versión

### Versionado Semántico

Este proyecto usa [Semantic Versioning](https://semver.org/):

- **MAJOR**: Cambios incompatibles con versiones anteriores
- **MINOR**: Nuevas funcionalidades compatibles hacia atrás
- **PATCH**: Correcciones de bugs compatibles hacia atrás

### Convenciones de Commit

Usamos [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` Nuevas funcionalidades
- `fix:` Correcciones de bugs
- `docs:` Cambios en documentación
- `style:` Cambios de formato (no afectan código)
- `refactor:` Refactoring de código
- `test:` Añadir o corregir pruebas
- `chore:` Cambios en build o herramientas

### Proceso de Release

1. **Desarrollo**: Cambios en rama `develop`
2. **Testing**: Pruebas en entorno de staging
3. **Release**: Merge a `main` con tag de versión
4. **Deployment**: Despliegue automático a AWS

---

## 🔗 Enlaces Útiles

- [GitHub Repository](https://github.com/tu-usuario/serverless-actor-model)
- [API Documentation](https://tu-api-url.com/docs)
- [Issues](https://github.com/tu-usuario/serverless-actor-model/issues)
- [Releases](https://github.com/tu-usuario/serverless-actor-model/releases)
