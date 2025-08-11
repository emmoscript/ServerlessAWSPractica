from pydantic import BaseModel, Field
from typing import List, Any, Optional, Dict
from enum import Enum

class TaskType(str, Enum):
    """Tipos de tareas disponibles."""
    SUM = "sum"
    STRING_PROCESS = "string_process"
    MULTIPLY = "multiply"

class TaskRequest(BaseModel):
    """Modelo para solicitudes de tareas."""
    task_id: str = Field(..., description="ID único de la tarea")
    type: TaskType = Field(..., description="Tipo de tarea a procesar")
    data: Any = Field(..., description="Datos para procesar")
    
    class Config:
        schema_extra = {
            "example": {
                "task_id": "task-123",
                "type": "sum",
                "data": [1, 2, 3, 4, 5]
            }
        }

class WorkerConfig(BaseModel):
    """Modelo para configuración de workers."""
    num_workers: int = Field(default=3, ge=1, le=10, description="Número de workers a crear")
    failure_probability: float = Field(default=0.1, ge=0.0, le=1.0, description="Probabilidad de fallo de workers")

class TaskResponse(BaseModel):
    """Modelo para respuestas de tareas."""
    task_id: str
    worker_id: str
    result: Any
    status: str
    timestamp: float
    supervisor_id: Optional[str] = None
    error: Optional[str] = None
    restart_attempted: Optional[bool] = None

class SupervisorStatus(BaseModel):
    """Modelo para estado del supervisor."""
    supervisor_id: str
    total_workers: int
    total_tasks_processed: int
    failed_tasks: int
    success_rate: float
    worker_statuses: Dict[str, Dict[str, Any]]
    restart_counts: Dict[str, int]
    status: str

class BatchTaskRequest(BaseModel):
    """Modelo para solicitudes de múltiples tareas."""
    batch_id: str = Field(..., description="ID único del lote")
    tasks: List[TaskRequest] = Field(..., description="Lista de tareas a procesar")
    
    class Config:
        schema_extra = {
            "example": {
                "batch_id": "batch-123",
                "tasks": [
                    {
                        "task_id": "task-1",
                        "type": "sum",
                        "data": [1, 2, 3]
                    },
                    {
                        "task_id": "task-2",
                        "type": "string_process",
                        "data": "hello world"
                    }
                ]
            }
        }

class BatchTaskResponse(BaseModel):
    """Modelo para respuestas de múltiples tareas."""
    batch_id: str
    results: List[TaskResponse]
    total_tasks: int
    successful_tasks: int
    failed_tasks: int
    processing_time: float
