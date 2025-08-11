import asyncio
import threading
import time
import random
import uuid
from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from enum import Enum
from .worker_actor import WorkerActor, ActorMessage

class SupervisorStatus(Enum):
    IDLE = "idle"
    BUSY = "busy"
    MANAGING = "managing"

@dataclass
class SupervisorMessage:
    message_id: str
    message_type: str
    data: Any
    timestamp: float
    sender: Optional[str] = None
    response_queue: Optional[asyncio.Queue] = None

@dataclass
class PendingTask:
    task_id: str
    worker_id: str
    response_queue: asyncio.Queue
    timestamp: float

class SupervisorActor:
    def __init__(self, supervisor_id: str = "supervisor-1"):
        self.supervisor_id = supervisor_id
        self.workers = {}
        self.worker_status = {}
        self.restart_count = {}
        self.max_restarts = 3
        self.total_tasks_processed = 0
        self.failed_tasks = 0
        self.status = SupervisorStatus.IDLE
        self.message_queue = asyncio.Queue()
        self.actor_thread = None
        self.running = False
        self.lock = threading.Lock()
        self.last_activity = time.time()
        # Nuevo: registro de tareas pendientes
        self.pending_tasks: Dict[str, PendingTask] = {}
        print(f"🎯 Supervisor Actor {supervisor_id} inicializado")

    def start(self):
        """Inicia el supervisor en un hilo separado"""
        if not self.running:
            self.running = True
            self.actor_thread = threading.Thread(target=self._actor_loop, daemon=True)
            self.actor_thread.start()
            print(f"🔄 Supervisor Actor {self.supervisor_id} iniciado")

    def stop(self):
        """Detiene el supervisor y todos los workers"""
        self.running = False
        for worker in self.workers.values():
            worker.stop()
        if self.actor_thread:
            self.actor_thread.join(timeout=5)
        print(f"⏹️ Supervisor Actor {self.supervisor_id} detenido")

    def _actor_loop(self):
        """Loop principal del supervisor"""
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        self._loop = loop  # Almacenar referencia al loop
        
        try:
            while self.running:
                try:
                    # Procesar mensajes de forma asíncrona
                    message = loop.run_until_complete(
                        asyncio.wait_for(self.message_queue.get(), timeout=1.0)
                    )
                    self._process_message(message)
                except asyncio.TimeoutError:
                    continue
                except Exception as e:
                    print(f"❌ Error en Supervisor Actor {self.supervisor_id}: {e}")
        finally:
            loop.close()
            self._loop = None

    def _process_message(self, message: SupervisorMessage):
        """Procesa un mensaje recibido"""
        try:
            self.status = SupervisorStatus.BUSY
            self.last_activity = time.time()
            
            if message.message_type == "submit_task":
                result = self._submit_task(message.data, message.response_queue)
                print(f"📤 Supervisor {self.supervisor_id} envió tarea: {result}")
            elif message.message_type == "create_worker":
                result = self._create_worker(message.data)
                print(f"👷 Supervisor {self.supervisor_id} creó worker: {result}")
            elif message.message_type == "get_status":
                result = self.get_status()
                print(f"📊 Supervisor {self.supervisor_id} status: {result}")
            elif message.message_type == "set_failure_probability":
                result = self._set_worker_failure_probability(message.data)
                print(f"⚙️ Supervisor {self.supervisor_id} configuró workers: {result}")
            elif message.message_type == "worker_result":
                # Nuevo: procesar resultado del worker
                result = self._handle_worker_result(message.data)
                print(f"📥 Supervisor {self.supervisor_id} recibió resultado: {result}")
            
            self.status = SupervisorStatus.IDLE
            
        except Exception as e:
            print(f"❌ Error procesando mensaje en Supervisor {self.supervisor_id}: {e}")

    def send_message(self, message_type: str, data: Any, sender: Optional[str] = None, response_queue: Optional[asyncio.Queue] = None) -> str:
        """Envía un mensaje al supervisor"""
        message_id = str(uuid.uuid4())
        message = SupervisorMessage(
            message_id=message_id,
            message_type=message_type,
            data=data,
            timestamp=time.time(),
            sender=sender,
            response_queue=response_queue
        )
        
        # Usar asyncio.run_coroutine_threadsafe para enviar mensajes de forma segura
        if hasattr(self, '_loop'):
            future = asyncio.run_coroutine_threadsafe(
                self.message_queue.put(message), self._loop
            )
            future.result()
        else:
            # Fallback para cuando el loop no está disponible
            asyncio.create_task(self.message_queue.put(message))
        
        return message_id

    def _create_worker(self, worker_config: Dict[str, Any]) -> Dict[str, Any]:
        """Crea un nuevo worker"""
        try:
            worker_id = worker_config.get("worker_id", f"worker-{len(self.workers) + 1}")
            
            if worker_id in self.workers:
                return {"error": f"Worker {worker_id} ya existe"}
            
            # Crear worker
            worker = WorkerActor(worker_id)
            
            # Establecer referencia al supervisor
            worker.set_supervisor_reference(self)
            
            # Inicializar worker
            worker.start()
            
            # Registrar worker
            self.workers[worker_id] = worker
            self.worker_status[worker_id] = "idle"
            self.restart_count[worker_id] = 0
            
            print(f"👷 Worker {worker_id} creado y registrado")
            
            return {
                "success": True,
                "worker_id": worker_id,
                "message": f"Worker {worker_id} creado exitosamente"
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Error creando worker: {str(e)}"
            }

    def _submit_task(self, task_data: Dict[str, Any], response_queue: Optional[asyncio.Queue] = None) -> Dict[str, Any]:
        """Envía una tarea a un worker disponible"""
        if not self.workers:
            return {"error": "No hay workers disponibles"}
        
        # Seleccionar un worker aleatorio
        available_workers = [
            worker_id for worker_id, worker in self.workers.items()
            if worker.is_healthy and worker.status.value == "idle"
        ]
        
        if not available_workers:
            return {"error": "No hay workers saludables disponibles"}
        
        worker_id = random.choice(available_workers)
        worker = self.workers[worker_id]
        task_id = task_data.get("task_id", str(uuid.uuid4()))
        
        try:
            # Enviar tarea al worker (versión simplificada)
            task_data_with_id = task_data.copy()
            task_data_with_id["task_id"] = task_id
            task_data_with_id["supervisor_id"] = self.supervisor_id
            
            message_id = worker.send_message("process_task", task_data_with_id, self.supervisor_id)
            self.total_tasks_processed += 1
            
            return {
                "task_id": task_id,
                "worker_id": worker_id,
                "message_id": message_id,
                "status": "submitted",
                "timestamp": time.time()
            }
            
        except Exception as e:
            self.failed_tasks += 1
            print(f"❌ Error enviando tarea a worker {worker_id}: {e}")
            
            # Intentar reiniciar el worker si es posible
            restart_result = self._restart_worker(worker_id)
            
            return {
                "task_id": task_id,
                "worker_id": worker_id,
                "error": str(e),
                "restart_attempted": restart_result.get("success", False),
                "status": "failed",
                "timestamp": time.time()
            }

    def _handle_worker_result(self, result_data: Dict[str, Any]) -> Dict[str, Any]:
        """Maneja el resultado de un worker"""
        task_id = result_data.get("task_id")
        worker_id = result_data.get("worker_id")
        
        if task_id not in self.pending_tasks:
            print(f"⚠️ Resultado recibido para tarea {task_id} que no está pendiente")
            return {"status": "unknown_task"}
        
        pending_task = self.pending_tasks[task_id]
        
        # Crear respuesta completa
        response = {
            "task_id": task_id,
            "worker_id": worker_id,
            "status": "completed",
            "result": result_data.get("result"),
            "task_type": result_data.get("task_type"),
            "timestamp": time.time(),
            "message": "Tarea completada exitosamente"
        }
        
        # Enviar respuesta a la cola original
        try:
            if hasattr(self, '_loop'):
                future = asyncio.run_coroutine_threadsafe(
                    pending_task.response_queue.put(response), self._loop
                )
                future.result()
            else:
                asyncio.create_task(pending_task.response_queue.put(response))
            
            # Limpiar tarea pendiente
            del self.pending_tasks[task_id]
            
            return {"status": "response_sent", "task_id": task_id}
            
        except Exception as e:
            print(f"❌ Error enviando respuesta para tarea {task_id}: {e}")
            return {"status": "error", "error": str(e)}

    def _restart_worker(self, worker_id: str) -> Dict[str, Any]:
        """Reinicia un worker fallido"""
        if worker_id not in self.workers:
            return {"success": False, "error": f"Worker {worker_id} no encontrado"}
        
        if self.restart_count[worker_id] >= self.max_restarts:
            return {
                "success": False, 
                "error": f"Worker {worker_id} excedió el máximo de reinicios ({self.max_restarts})"
            }
        
        try:
            # Detener el worker actual
            old_worker = self.workers[worker_id]
            old_worker.stop()
            
            # Crear un nuevo worker
            new_worker = WorkerActor(worker_id)
            
            # Establecer referencia al supervisor
            new_worker.set_supervisor_reference(self)
            
            # Inicializar worker
            new_worker.start()
            
            # Actualizar referencias
            self.workers[worker_id] = new_worker
            self.worker_status[worker_id] = "restarted"
            self.restart_count[worker_id] += 1
            
            print(f"🔄 Worker {worker_id} reiniciado (intento {self.restart_count[worker_id]})")
            
            return {
                "success": True,
                "worker_id": worker_id,
                "restart_count": self.restart_count[worker_id],
                "message": f"Worker {worker_id} reiniciado exitosamente"
            }
            
        except Exception as e:
            return {
                "success": False,
                "worker_id": worker_id,
                "error": str(e)
            }

    def _set_worker_failure_probability(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Configura la probabilidad de fallo para todos los workers"""
        probability = config.get("probability", 0.1)
        results = {}
        
        for worker_id, worker in self.workers.items():
            try:
                worker.send_message("set_failure_probability", {"probability": probability})
                results[worker_id] = {"success": True, "probability": probability}
            except Exception as e:
                results[worker_id] = {"success": False, "error": str(e)}
        
        return {
            "supervisor_id": self.supervisor_id,
            "probability": probability,
            "results": results
        }

    def get_status(self) -> Dict[str, Any]:
        """Obtiene el estado actual del supervisor y todos los workers"""
        worker_statuses = {}
        for worker_id, worker in self.workers.items():
            worker_statuses[worker_id] = worker.get_status()
        
        return {
            "supervisor_id": self.supervisor_id,
            "status": self.status.value,
            "total_workers": len(self.workers),
            "total_tasks_processed": self.total_tasks_processed,
            "failed_tasks": self.failed_tasks,
            "success_rate": (self.total_tasks_processed - self.failed_tasks) / max(self.total_tasks_processed, 1),
            "worker_statuses": worker_statuses,
            "restart_counts": self.restart_count,
            "last_activity": self.last_activity
        }

    def create_workers(self, count: int = 3) -> Dict[str, Any]:
        """Crea múltiples workers"""
        results = []
        for i in range(count):
            worker_id = f"worker-{len(self.workers) + 1}"
            result = self._create_worker({"worker_id": worker_id})
            results.append(result)
        
        return {
            "supervisor_id": self.supervisor_id,
            "workers_created": count,
            "results": results
        }

    def health_check(self) -> Dict[str, Any]:
        """Realiza un health check de todos los workers"""
        health_status = {
            "supervisor_healthy": True,
            "workers_healthy": 0,
            "workers_total": len(self.workers),
            "unhealthy_workers": []
        }
        
        for worker_id, worker in self.workers.items():
            if worker.is_healthy:
                health_status["workers_healthy"] += 1
            else:
                health_status["unhealthy_workers"].append(worker_id)
        
        return health_status
