import os
import json
import time
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from mangum import Mangum
from .actor_service import actor_service
from .models import (
    TaskRequest, TaskResponse, BatchTaskRequest, BatchTaskResponse,
    SupervisorStatus, WorkerConfig
)

# Crear aplicación FastAPI
app = FastAPI(
    title="Actor Model Serverless API",
    description="API para procesamiento de tareas usando el Modelo de Actores con Ray",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    """Inicializar el sistema de actores al arrancar."""
    print("🚀 Iniciando Actor Model Serverless API...")
    
    # Inicializar sistema de actores
    init_result = actor_service.initialize()
    if init_result["status"] == "failed":
        print(f"❌ Error inicializando sistema de actores: {init_result.get('error')}")
        return
    
    # Crear workers por defecto
    workers_result = actor_service.create_workers(3)
    if workers_result["status"] == "failed":
        print(f"❌ Error creando workers: {workers_result.get('error')}")
        return
    
    print("✅ Sistema de actores inicializado correctamente")

@app.on_event("shutdown")
async def shutdown_event():
    """Apagar el sistema de actores al cerrar."""
    print("🛑 Apagando Actor Model Serverless API...")
    actor_service.shutdown()

@app.get("/", tags=["Health"])
async def root():
    """Endpoint de salud."""
    return {
        "message": "Actor Model Serverless API",
        "version": "1.0.0",
        "status": "running",
        "timestamp": time.time()
    }

@app.get("/health", tags=["Health"])
async def health_check():
    """Verificar el estado de salud del sistema."""
    try:
        status = actor_service.get_supervisor_status()
        return {
            "status": "healthy",
            "supervisor_status": status.dict(),
            "timestamp": time.time()
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e),
            "timestamp": time.time()
        }

@app.post("/initialize", tags=["Setup"])
async def initialize_system(config: WorkerConfig):
    """Inicializar el sistema de actores con configuración personalizada."""
    try:
        # Reinicializar si es necesario
        if actor_service.is_initialized:
            actor_service.shutdown()
        
        init_result = actor_service.initialize()
        if init_result["status"] == "failed":
            raise HTTPException(status_code=500, detail=init_result["error"])
        
        # Crear workers con configuración
        workers_result = actor_service.create_workers(config.num_workers)
        if workers_result["status"] == "failed":
            raise HTTPException(status_code=500, detail=workers_result["error"])
        
        # Establecer probabilidad de fallo
        if config.failure_probability > 0:
            actor_service.set_failure_probability(config.failure_probability)
        
        return {
            "message": "Sistema inicializado correctamente",
            "config": config.dict(),
            "workers_created": workers_result["workers_created"],
            "timestamp": time.time()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/task", response_model=TaskResponse, tags=["Tasks"])
async def process_single_task(task_request: TaskRequest):
    """Procesar una tarea individual."""
    try:
        if not actor_service.is_initialized:
            raise HTTPException(status_code=503, detail="Sistema de actores no inicializado")
        
        result = actor_service.process_task(task_request)
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/tasks/batch", response_model=BatchTaskResponse, tags=["Tasks"])
async def process_batch_tasks(batch_request: BatchTaskRequest):
    """Procesar múltiples tareas en lote."""
    try:
        if not actor_service.is_initialized:
            raise HTTPException(status_code=503, detail="Sistema de actores no inicializado")
        
        result = actor_service.process_batch_tasks(batch_request)
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/status", response_model=SupervisorStatus, tags=["Monitoring"])
async def get_supervisor_status():
    """Obtener el estado completo del supervisor y sus workers."""
    try:
        if not actor_service.is_initialized:
            raise HTTPException(status_code=503, detail="Sistema de actores no inicializado")
        
        status = actor_service.get_supervisor_status()
        return status
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/config/failure-probability", tags=["Configuration"])
async def set_failure_probability(probability: float):
    """Establecer la probabilidad de fallo para los workers."""
    try:
        if not actor_service.is_initialized:
            raise HTTPException(status_code=503, detail="Sistema de actores no inicializado")
        
        if not 0.0 <= probability <= 1.0:
            raise HTTPException(status_code=400, detail="La probabilidad debe estar entre 0.0 y 1.0")
        
        result = actor_service.set_failure_probability(probability)
        return {
            "message": "Probabilidad de fallo actualizada",
            "new_probability": probability,
            "results": result,
            "timestamp": time.time()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/demo/failure-test", tags=["Demo"])
async def demo_failure_test():
    """Demo para probar la tolerancia a fallos."""
    try:
        if not actor_service.is_initialized:
            raise HTTPException(status_code=503, detail="Sistema de actores no inicializado")
        
        # Configurar alta probabilidad de fallo
        actor_service.set_failure_probability(0.3)
        
        # Crear múltiples tareas para probar fallos
        tasks = []
        for i in range(10):
            task = TaskRequest(
                task_id=f"demo-task-{i}",
                type="sum",
                data=[i, i+1, i+2]
            )
            tasks.append(task)
        
        batch_request = BatchTaskRequest(batch_id="demo-batch", tasks=tasks)
        result = actor_service.process_batch_tasks(batch_request)
        
        return {
            "message": "Demo de tolerancia a fallos completado",
            "failure_probability": 0.3,
            "results": result.dict(),
            "timestamp": time.time()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Handler para AWS Lambda
handler = Mangum(app, lifespan="off")

# Para desarrollo local
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
