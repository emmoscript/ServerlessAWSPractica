#!/usr/bin/env python3
"""
Script para crear guión de presentación en video
Actividad Semana 14: Modelo de Actores y Arquitecturas Serverless
"""

import json
import time
from datetime import datetime

def create_presentation_script():
    """Genera el guión completo para la presentación en video"""
    
    script = """
# 🎬 GUION DE PRESENTACIÓN EN VIDEO
# Modelo de Actores y Arquitecturas Serverless
# Duración estimada: 10-15 minutos

## 📋 ESTRUCTURA DE LA PRESENTACIÓN

### 1. INTRODUCCIÓN (2 minutos)
- Saludo y presentación personal
- Título del proyecto: "Modelo de Actores y Arquitecturas Serverless"
- Objetivos de la actividad
- Tecnologías utilizadas: Python, AWS Lambda, FastAPI, asyncio/threading

### 2. EXPLICACIÓN TEÓRICA (3 minutos)
- ¿Qué es el Modelo de Actores?
  * Paradigma de programación concurrente
  * Actores que se comunican por mensajes
  * Aislamiento y tolerancia a fallos
- ¿Qué es Serverless?
  * Arquitectura sin servidores
  * Escalabilidad automática
  * Modelo pay-per-use

### 3. ARQUITECTURA DEL SISTEMA (2 minutos)
- Diagrama de la arquitectura
- Componentes principales:
  * Supervisor Actor
  * Worker Actors
  * API Gateway
  * AWS Lambda
  * CloudWatch

### 4. DEMOSTRACIÓN EN VIVO (5 minutos)
- Mostrar el código desplegado
- Ejecutar pruebas en tiempo real
- Demostrar tolerancia a fallos
- Mostrar logs y métricas

### 5. CONCLUSIONES (2 minutos)
- Resultados obtenidos
- Aprendizajes clave
- Ventajas y desventajas
- Próximos pasos

## 🎯 PUNTOS CLAVE A DESTACAR

### Conceptos Teóricos
1. **Modelo de Actores**: Explicar los principios fundamentales
2. **Serverless**: Ventajas y limitaciones
3. **Tolerancia a Fallos**: Patrones de supervisión
4. **Escalabilidad**: Automática vs manual

### Implementación Técnica
1. **Arquitectura**: Diagrama claro del sistema
2. **Código**: Explicar componentes principales
3. **Deployment**: Proceso de despliegue en AWS
4. **Testing**: Validación de funcionalidades

### Demostración Práctica
1. **API Funcionando**: Mostrar endpoints activos
2. **Procesamiento de Tareas**: Ejemplos reales
3. **Tolerancia a Fallos**: Simular fallos y reinicios
4. **Métricas**: Mostrar estadísticas del sistema

## 📝 GUION DETALLADO

### INTRODUCCIÓN
"Hola, mi nombre es [Tu Nombre] y hoy voy a presentar mi proyecto para la Actividad Semana 14 de Programación Paralela y Distribuida. El proyecto se titula 'Modelo de Actores y Arquitecturas Serverless' y demuestra la implementación de un sistema basado en el Modelo de Actores desplegado en AWS Lambda."

### EXPLICACIÓN TEÓRICA
"El Modelo de Actores es un paradigma de programación concurrente que conceptualiza el cómputo como un conjunto de actores que se comunican exclusivamente mediante mensajes. Los actores no comparten estado mutable, lo que elimina la necesidad de locks y mecanismos de sincronización tradicionales."

"Por otro lado, Serverless es un modelo de ejecución en la nube donde el proveedor maneja automáticamente la asignación de recursos computacionales. Esto nos proporciona escalabilidad automática, mantenimiento cero de servidores, y un modelo de costos pay-per-use."

### ARQUITECTURA
"La arquitectura de nuestro sistema consta de varios componentes: API Gateway que recibe las peticiones HTTP, AWS Lambda que ejecuta nuestro código, un Supervisor Actor que gestiona los Workers, y CloudWatch para el monitoreo y logs."

### DEMOSTRACIÓN
"Ahora voy a demostrar el sistema funcionando. Primero, voy a mostrar que la API está desplegada y funcionando correctamente..."

[DEMOSTRAR EN VIVO]
1. Abrir navegador y mostrar la API desplegada
2. Ejecutar script de pruebas
3. Mostrar logs en tiempo real
4. Demostrar tolerancia a fallos

### CONCLUSIONES
"En conclusión, hemos logrado implementar exitosamente un sistema basado en el Modelo de Actores en una arquitectura serverless. El proyecto demuestra que es posible combinar ambos paradigmas para crear sistemas escalables, tolerantes a fallos y fáciles de mantener."

## 🎬 INSTRUCCIONES PARA GRABACIÓN

### Herramientas Recomendadas
- **Grabación de Pantalla**: OBS Studio, Camtasia, o similar
- **Edición**: DaVinci Resolve, Adobe Premiere, o similar
- **Audio**: Micrófono de buena calidad

### Configuración de Grabación
- Resolución: 1920x1080 (Full HD)
- FPS: 30
- Audio: 44.1 kHz, 16-bit
- Duración: 10-15 minutos máximo

### Estructura de Grabación
1. **Intro**: 30 segundos
2. **Explicación Teórica**: 3 minutos
3. **Arquitectura**: 2 minutos
4. **Demo en Vivo**: 5 minutos
5. **Conclusiones**: 2 minutos

### Consejos para la Grabación
- Hablar claro y pausado
- Usar capturas de pantalla de buena calidad
- Mostrar el código relevante
- Ejecutar las pruebas en tiempo real
- Explicar cada paso del proceso

## 📊 MÉTRICAS DE ÉXITO

### Criterios de Evaluación
- ✅ Explicación clara de conceptos teóricos
- ✅ Demostración funcional del sistema
- ✅ Exposición de tolerancia a fallos
- ✅ Calidad de presentación
- ✅ Duración apropiada (10-15 minutos)

### Elementos a Incluir
- Diagramas de arquitectura
- Código comentado
- Ejemplos de ejecución
- Logs y métricas
- Comparación de enfoques

## 🎯 CHECKLIST FINAL

### Antes de Grabar
- [ ] API desplegada y funcionando
- [ ] Scripts de prueba listos
- [ ] Código comentado y organizado
- [ ] Diagramas preparados
- [ ] Audio y video configurados

### Durante la Grabación
- [ ] Introducción clara
- [ ] Explicación teórica completa
- [ ] Demostración en vivo exitosa
- [ ] Conclusiones apropiadas
- [ ] Duración dentro del límite

### Después de Grabar
- [ ] Revisar calidad de audio
- [ ] Verificar claridad de video
- [ ] Editar si es necesario
- [ ] Subir a plataforma (YouTube, etc.)
- [ ] Incluir link en el informe

## 🔗 ENLACES ÚTILES

### Documentación
- README.md: Instrucciones completas del proyecto
- REPORT.md: Informe técnico detallado
- API Documentation: /docs en la aplicación desplegada

### Herramientas
- OBS Studio: https://obsproject.com/
- DaVinci Resolve: https://www.blackmagicdesign.com/
- AWS Console: https://console.aws.amazon.com/

## 📝 NOTAS ADICIONALES

### Puntos a Enfatizar
1. **Innovación**: Combinación de Modelo de Actores con Serverless
2. **Funcionalidad**: Sistema completamente operativo
3. **Escalabilidad**: Beneficios de la arquitectura serverless
4. **Tolerancia a Fallos**: Patrones de supervisión implementados
5. **Testing**: Validación completa de funcionalidades

### Posibles Preguntas
- ¿Por qué usar asyncio/threading en lugar de Akka?
- ¿Cuáles son las limitaciones del serverless?
- ¿Cómo se maneja el estado en un entorno stateless?
- ¿Qué ventajas tiene esta implementación?

### Respuestas Preparadas
- "Usamos asyncio/threading por simplicidad de despliegue y compatibilidad con Python"
- "Las limitaciones incluyen cold starts y límites de tiempo de ejecución"
- "El estado se mantiene en memoria durante la ejecución de la función"
- "Combina escalabilidad automática con patrones robustos de concurrencia"

---

**¡ÉXITO EN TU PRESENTACIÓN! 🎉**
"""

    return script

def generate_demo_commands():
    """Genera comandos para la demostración en vivo"""
    
    commands = """
# 🎬 COMANDOS PARA DEMOSTRACIÓN EN VIVO

## 1. Verificar API Desplegada
```bash
# Obtener URL de la API
npx serverless info

# URL actual: https://y52n8kbjth.execute-api.us-east-1.amazonaws.com
```

## 2. Mostrar Health Check
```bash
curl https://y52n8kbjth.execute-api.us-east-1.amazonaws.com/health
```

## 3. Inicializar Sistema
```bash
curl -X POST https://y52n8kbjth.execute-api.us-east-1.amazonaws.com/initialize \
  -H "Content-Type: application/json" \
  -d '{"num_workers": 3, "failure_probability": 0.1}'
```

## 4. Procesar Tarea Individual
```bash
curl -X POST https://y52n8kbjth.execute-api.us-east-1.amazonaws.com/task \
  -H "Content-Type: application/json" \
  -d '{"task_id": "demo-1", "type": "sum", "data": [1, 2, 3, 4, 5]}'
```

## 5. Procesar Tareas en Lote
```bash
curl -X POST https://y52n8kbjth.execute-api.us-east-1.amazonaws.com/tasks/batch \
  -H "Content-Type: application/json" \
  -d '{
    "batch_id": "demo-batch",
    "tasks": [
      {"task_id": "task-1", "type": "sum", "data": [10, 20, 30]},
      {"task_id": "task-2", "type": "string_process", "data": "hello world"},
      {"task_id": "task-3", "type": "multiply", "data": [5, 6]}
    ]
  }'
```

## 6. Mostrar Estado del Sistema
```bash
curl https://y52n8kbjth.execute-api.us-east-1.amazonaws.com/status
```

## 7. Configurar Alta Probabilidad de Fallo
```bash
curl -X POST "https://y52n8kbjth.execute-api.us-east-1.amazonaws.com/config/failure-probability?probability=0.5"
```

## 8. Demo de Tolerancia a Fallos
```bash
curl -X POST https://y52n8kbjth.execute-api.us-east-1.amazonaws.com/demo/failure-test
```

## 9. Mostrar Logs en Tiempo Real
```bash
npx serverless logs -f actorModelAPI --tail
```

## 10. Ejecutar Script de Testing Completo
```bash
python scripts/test_deployed.py
```

## 🎯 SECUENCIA DE DEMOSTRACIÓN

### Paso 1: Introducción (30 segundos)
- Mostrar la URL de la API desplegada
- Explicar que está funcionando en AWS Lambda

### Paso 2: Health Check (30 segundos)
- Ejecutar health check
- Mostrar que el sistema responde

### Paso 3: Inicialización (1 minuto)
- Inicializar el sistema con 3 workers
- Explicar que se crean los actores

### Paso 4: Tarea Individual (1 minuto)
- Procesar una tarea de suma
- Mostrar la respuesta del worker

### Paso 5: Tareas en Lote (1 minuto)
- Procesar múltiples tareas
- Mostrar distribución entre workers

### Paso 6: Estado del Sistema (1 minuto)
- Mostrar métricas y estado de workers
- Explicar supervisión

### Paso 7: Tolerancia a Fallos (1 minuto)
- Configurar alta probabilidad de fallo
- Ejecutar demo y mostrar reinicios

### Paso 8: Logs en Vivo (30 segundos)
- Mostrar logs de CloudWatch
- Explicar monitoreo

## 📊 RESULTADOS ESPERADOS

### Health Check
```json
{
  "status": "healthy",
  "system_health": {
    "status": "healthy",
    "workers_healthy": 3,
    "workers_total": 3
  }
}
```

### Inicialización
```json
{
  "message": "Sistema inicializado correctamente",
  "workers_created": 3,
  "timestamp": 1754860503.6072683
}
```

### Tarea Procesada
```json
{
  "task_id": "demo-1",
  "worker_id": "worker-2",
  "status": "submitted",
  "timestamp": 1754860504.9620512
}
```

### Estado del Sistema
```json
{
  "supervisor_id": "supervisor-1",
  "total_workers": 6,
  "total_tasks_processed": 5,
  "success_rate": 0.8,
  "worker_statuses": {
    "worker-1": {
      "status": "idle",
      "is_healthy": true,
      "task_count": 2
    }
  }
}
```

## 🎬 CONSEJOS PARA LA GRABACIÓN

1. **Preparación**: Ejecutar todos los comandos antes de grabar
2. **Pausas**: Hacer pausas entre comandos para explicar
3. **Zoom**: Hacer zoom en las respuestas JSON importantes
4. **Audio**: Explicar cada paso mientras se ejecuta
5. **Edición**: Cortar pausas largas en post-producción

## 📝 NOTAS PARA LA PRESENTACIÓN

- Mantener un ritmo constante
- Explicar conceptos técnicos de forma clara
- Mostrar tanto éxitos como manejo de errores
- Enfatizar la escalabilidad y tolerancia a fallos
- Concluir con los beneficios de la combinación de paradigmas
"""

    return commands

def main():
    """Función principal que genera toda la documentación para la presentación"""
    
    print("🎬 GENERANDO DOCUMENTACIÓN PARA PRESENTACIÓN EN VIDEO")
    print("=" * 60)
    
    # Generar guión
    script = create_presentation_script()
    
    # Generar comandos de demostración
    commands = generate_demo_commands()
    
    # Guardar en archivos
    with open("PRESENTATION_SCRIPT.md", "w", encoding="utf-8") as f:
        f.write(script)
    
    with open("DEMO_COMMANDS.md", "w", encoding="utf-8") as f:
        f.write(commands)
    
    print("✅ Guión de presentación guardado en: PRESENTATION_SCRIPT.md")
    print("✅ Comandos de demostración guardados en: DEMO_COMMANDS.md")
    print("\n📋 PRÓXIMOS PASOS:")
    print("1. Revisar el guión de presentación")
    print("2. Practicar los comandos de demostración")
    print("3. Configurar herramientas de grabación")
    print("4. Grabar la presentación")
    print("5. Editar y subir el video")
    print("6. Incluir el link en el informe")
    
    print("\n🎯 RECORDATORIOS IMPORTANTES:")
    print("- Duración máxima: 15 minutos")
    print("- Incluir explicación teórica y demostración práctica")
    print("- Mostrar tolerancia a fallos en vivo")
    print("- Explicar ventajas de la combinación de paradigmas")
    print("- Subir video a YouTube o plataforma similar")
    
    print("\n🎉 ¡BUENA SUERTE CON TU PRESENTACIÓN!")

if __name__ == "__main__":
    main()
