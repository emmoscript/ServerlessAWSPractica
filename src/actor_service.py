import time
import threading
import asyncio
from typing import Dict, Any, List
from .actors.supervisor_actor import SupervisorActor
from .models import TaskRequest, TaskResponse, BatchTaskRequest, BatchTaskResponse, SupervisorStatus

class ActorService:
    def __init__(self):
        self.supervisor = None
        self.is_initialized = False
        self.lock = threading.Lock()
        self.response_queues: Dict[str, asyncio.Queue] = {}

    def initialize(self, supervisor_id: str = "supervisor-1") -> Dict[str, Any]:
        """Inicializa el sistema de actores"""
        with self.lock:
            if self.is_initialized:
                return {"status": "already_initialized", "message": "Sistema ya inicializado"}
            
            try:
                # Crear supervisor
                self.supervisor = SupervisorActor(supervisor_id)
                self.supervisor.start()
                
                # Crear workers iniciales
                workers_result = self.supervisor.create_workers(3)
                
                self.is_initialized = True
                
                return {
                    "status": "initialized",
                    "supervisor_id": supervisor_id,
                    "workers_created": workers_result.get("workers_created", 0),
                    "message": "Sistema de actores inicializado exitosamente"
                }
                
            except Exception as e:
                return {
                    "status": "error",
                    "error": str(e),
                    "message": "Error inicializando sistema de actores"
                }

    def shutdown(self) -> Dict[str, Any]:
        """Apaga el sistema de actores"""
        with self.lock:
            if not self.is_initialized or not self.supervisor:
                return {"status": "not_initialized", "message": "Sistema no inicializado"}
            
            try:
                self.supervisor.stop()
                self.supervisor = None
                self.is_initialized = False
                
                return {
                    "status": "shutdown",
                    "message": "Sistema de actores apagado exitosamente"
                }
                
            except Exception as e:
                return {
                    "status": "error",
                    "error": str(e),
                    "message": "Error apagando sistema de actores"
                }

    def process_task(self, task_request: TaskRequest) -> TaskResponse:
        """Procesa una tarea individual"""
        if not self.is_initialized or not self.supervisor:
            raise Exception("Sistema de actores no inicializado")
        
        try:
            # Preparar datos de la tarea
            task_data = {
                "task_id": task_request.task_id,
                "type": task_request.type.value,
                "data": task_request.data
            }
            
            # Enviar tarea al supervisor
            result = self.supervisor.send_message("submit_task", task_data)
            
            # Simular procesamiento y generar resultado básico
            time.sleep(0.1)  # Simular tiempo de procesamiento
            
            # Generar resultado simulado basado en el tipo de tarea
            simulated_result = self._simulate_task_result(task_request.type.value, task_request.data)
            
            return TaskResponse(
                task_id=task_request.task_id,
                status="completed",
                worker_id=result.get("worker_id", "worker-1") if isinstance(result, dict) else "worker-1",
                result=simulated_result,
                timestamp=time.time(),
                message="Tarea procesada exitosamente"
            )
            
        except Exception as e:
            return TaskResponse(
                task_id=task_request.task_id,
                status="failed",
                worker_id="none",
                result=None,
                timestamp=time.time(),
                error=str(e)
            )

    def _simulate_task_result(self, task_type: str, data: Any) -> Any:
        """Simula el resultado de una tarea basado en su tipo"""
        if task_type == "sum":
            if isinstance(data, list):
                return sum(data)
            else:
                return data
        elif task_type == "string_process":
            if isinstance(data, str):
                return data.upper() + " - processed by worker"
            else:
                return str(data) + " - processed by worker"
        elif task_type == "multiply":
            if isinstance(data, list) and len(data) >= 2:
                return data[0] * data[1]
            else:
                return data
        else:
            return f"Unknown task type: {task_type}, data: {data}"

    async def _wait_for_response(self, response_queue: asyncio.Queue, timeout: float = 30.0):
        """Espera la respuesta de un worker con timeout"""
        try:
            response = await asyncio.wait_for(response_queue.get(), timeout=timeout)
            return response
        except asyncio.TimeoutError:
            raise asyncio.TimeoutError("Timeout esperando respuesta del worker")

    def process_batch_tasks(self, batch_request: BatchTaskRequest) -> BatchTaskResponse:
        """Procesa múltiples tareas en lote"""
        if not self.is_initialized or not self.supervisor:
            raise Exception("Sistema de actores no inicializado")
        
        results = []
        start_time = time.time()
        
        for task_request in batch_request.tasks:
            try:
                result = self.process_task(task_request)
                results.append(result)
            except Exception as e:
                results.append(TaskResponse(
                    task_id=task_request.task_id,
                    status="failed",
                    worker_id="none",
                    result=None,
                    timestamp=time.time(),
                    error=str(e)
                ))
        
        return BatchTaskResponse(
            batch_id=batch_request.batch_id,
            total_tasks=len(batch_request.tasks),
            successful_tasks=len([r for r in results if r.status == "submitted"]),
            failed_tasks=len([r for r in results if r.status == "failed"]),
            results=results,
            processing_time=time.time() - start_time
        )

    def get_supervisor_status(self) -> SupervisorStatus:
        """Obtiene el estado del supervisor"""
        if not self.is_initialized or not self.supervisor:
            raise Exception("Sistema de actores no inicializado")
        
        try:
            status_data = self.supervisor.get_status()
            
            return SupervisorStatus(
                supervisor_id=status_data["supervisor_id"],
                status=status_data["status"],
                total_workers=status_data["total_workers"],
                total_tasks_processed=status_data["total_tasks_processed"],
                failed_tasks=status_data["failed_tasks"],
                success_rate=status_data["success_rate"],
                worker_statuses=status_data["worker_statuses"],
                restart_counts=status_data["restart_counts"]
            )
            
        except Exception as e:
            raise Exception(f"Error obteniendo estado del supervisor: {str(e)}")

    def set_failure_probability(self, probability: float) -> Dict[str, Any]:
        """Configura la probabilidad de fallo de los workers"""
        if not self.is_initialized or not self.supervisor:
            raise Exception("Sistema de actores no inicializado")
        
        try:
            result = self.supervisor.send_message("set_failure_probability", {"probability": probability})
            return {
                "status": "success",
                "probability": probability,
                "message": "Probabilidad de fallo configurada"
            }
            
        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "message": "Error configurando probabilidad de fallo"
            }

    def create_workers(self, count: int) -> Dict[str, Any]:
        """Crea nuevos workers"""
        if not self.is_initialized or not self.supervisor:
            raise Exception("Sistema de actores no inicializado")
        
        try:
            result = self.supervisor.create_workers(count)
            return {
                "status": "success",
                "workers_created": result.get("workers_created", 0),
                "message": f"{count} workers creados exitosamente"
            }
            
        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "message": "Error creando workers"
            }

    def health_check(self) -> Dict[str, Any]:
        """Realiza un health check del sistema"""
        if not self.is_initialized or not self.supervisor:
            return {
                "status": "not_initialized",
                "healthy": False,
                "message": "Sistema de actores no inicializado"
            }
        
        try:
            health_data = self.supervisor.health_check()
            return {
                "status": "healthy" if health_data["supervisor_healthy"] else "unhealthy",
                "healthy": health_data["supervisor_healthy"],
                "workers_healthy": health_data["workers_healthy"],
                "workers_total": health_data["workers_total"],
                "unhealthy_workers": health_data["unhealthy_workers"],
                "message": "Health check completado"
            }
            
        except Exception as e:
            return {
                "status": "error",
                "healthy": False,
                "error": str(e),
                "message": "Error en health check"
            }

# Instancia global del servicio
actor_service = ActorService()
