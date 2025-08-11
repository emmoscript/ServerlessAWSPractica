# 🚀 Sistema de Actores Serverless - Modelo de Actores con AWS Lambda

## 📋 Descripción

Sistema de procesamiento de tareas distribuido implementado con el **Modelo de Actores** y desplegado en **AWS Lambda**. Este proyecto demuestra cómo implementar una arquitectura de actores serverless para procesar tareas matemáticas y de texto de forma escalable y confiable.

## 🎯 Características

- ✅ **Arquitectura de Actores**: Supervisor y Workers distribuidos
- ✅ **Serverless**: Desplegado en AWS Lambda con API Gateway
- ✅ **Escalabilidad**: Múltiples workers procesando tareas en paralelo
- ✅ **Tolerancia a Fallos**: Sistema de reinicio automático de workers
- ✅ **API REST**: Endpoints para procesar tareas individuales y en lote
- ✅ **Monitoreo**: Health checks y métricas de rendimiento
- ✅ **Configuración Dinámica**: Probabilidad de fallos configurable

## 🏗️ Arquitectura

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Cliente       │    │   API Gateway   │    │   AWS Lambda    │
│                 │───▶│                 │───▶│                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │   FastAPI App   │
                                              └─────────────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │  Actor Service  │
                                              └─────────────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │   Supervisor    │
                                              │     Actor       │
                                              └─────────────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │   Worker        │
                                              │   Actors        │
                                              └─────────────────┘
```

## 🚀 Instalación y Despliegue

### Prerrequisitos

- Python 3.8+
- Node.js 14+
- AWS CLI configurado
- Cuenta de AWS con permisos para Lambda, API Gateway, CloudWatch

### Instalación Local

```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/serverless-actor-model.git
cd serverless-actor-model

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
npm install

# Configurar AWS (si no está configurado)
aws configure
```

### Despliegue a AWS

```bash
# Desplegar a AWS Lambda
npx serverless deploy

# Verificar el despliegue
npx serverless info
```

## 📖 Uso

### Endpoints Disponibles

#### 1. Procesar Tarea Individual
```bash
POST /task
Content-Type: application/json

{
  "task_id": "sum-001",
  "type": "sum",
  "data": [10, 20, 30, 40, 50]
}
```

#### 2. Procesar Tareas en Lote
```bash
POST /tasks/batch
Content-Type: application/json

{
  "batch_id": "batch-001",
  "tasks": [
    {
      "task_id": "sum-001",
      "type": "sum",
      "data": [1, 2, 3, 4, 5]
    },
    {
      "task_id": "string-001",
      "type": "string_process",
      "data": "hello world"
    }
  ]
}
```

#### 3. Verificar Estado del Sistema
```bash
GET /status
```

#### 4. Configurar Probabilidad de Fallos
```bash
POST /config/failure-probability
Content-Type: application/json

{
  "probability": 0.2
}
```

### Tipos de Tareas Soportadas

| Tipo | Descripción | Ejemplo de Entrada | Ejemplo de Salida |
|------|-------------|-------------------|-------------------|
| `sum` | Suma de números | `[10, 20, 30]` | `60` |
| `string_process` | Procesamiento de texto | `"hello world"` | `"HELLO WORLD - processed by worker"` |
| `multiply` | Multiplicación | `[7, 8]` | `56` |

## 🧪 Pruebas

### Ejecutar Demo Local
```bash
python scripts/demo_operations.py
```

### Ejecutar Demo contra API Desplegada
```bash
# Configurar la URL de la API en scripts/demo_operations.py
python scripts/demo_operations.py
```

## 📊 Monitoreo

### CloudWatch Logs
```bash
# Ver logs en tiempo real
aws logs tail /aws/lambda/actor-model-serverless-dev-actorModelAPI --follow
```

### Métricas Disponibles
- Tareas procesadas por segundo
- Tasa de éxito/fallo
- Tiempo de respuesta promedio
- Número de workers activos

## 🔧 Configuración

### Variables de Entorno
```bash
# En serverless.yml
environment:
  LOG_LEVEL: INFO
  MAX_WORKERS: 10
  TASK_TIMEOUT: 30
```

### Configuración de Workers
- **Número de workers**: Configurable en el despliegue
- **Probabilidad de fallos**: Ajustable dinámicamente
- **Tiempo de timeout**: Configurable por tarea

## 🏛️ Estructura del Proyecto

```
serverless-actor-model/
├── src/
│   ├── main.py                 # Aplicación FastAPI
│   ├── actor_service.py        # Servicio principal de actores
│   ├── models.py              # Modelos de datos
│   └── actors/
│       ├── supervisor_actor.py # Actor supervisor
│       └── worker_actor.py     # Actor worker
├── scripts/
│   └── demo_operations.py      # Script de demostración
├── docs/                      # Documentación
├── lambda_function.py         # Entry point AWS Lambda
├── serverless.yml            # Configuración Serverless Framework
├── requirements.txt          # Dependencias Python
├── package.json             # Dependencias Node.js
└── README.md               # Este archivo
```

## 🎓 Conceptos Implementados

### Modelo de Actores
- **Actores**: Entidades independientes que procesan mensajes
- **Supervisor**: Coordina y distribuye tareas a workers
- **Workers**: Procesan tareas específicas
- **Mensajes**: Comunicación asíncrona entre actores

### Patrones de Diseño
- **Actor Pattern**: Cada actor maneja su propio estado
- **Supervisor Pattern**: Monitoreo y recuperación de fallos
- **Message Passing**: Comunicación desacoplada
- **Thread Pool**: Workers ejecutándose en hilos separados

## 🤝 Contribuir

1. Fork el proyecto
2. Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👨‍💻 Autor

**Tu Nombre** - [tu-email@ejemplo.com](mailto:tu-email@ejemplo.com)

## 🙏 Agradecimientos

- Universidad Iberoamericana - UNIBE
- AWS Lambda por la infraestructura serverless
- FastAPI por el framework web moderno
- Serverless Framework por las herramientas de despliegue

## 📞 Soporte

Si tienes preguntas o problemas:

1. Revisa la [documentación](docs/)
2. Busca en los [issues](https://github.com/tu-usuario/serverless-actor-model/issues)
3. Crea un nuevo issue si no encuentras la respuesta

---

⭐ **¡No olvides darle una estrella al proyecto si te fue útil!**#   S e r v e r l e s s A W S P r a c t i c a  
 