import asyncio
import threading
import time
import random
import uuid
from typing import Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum

class ActorStatus(Enum):
    IDLE = "idle"
    BUSY = "busy"
    FAILED = "failed"
    RESTARTING = "restarting"

@dataclass
class ActorMessage:
    message_id: str
    message_type: str
    data: Any
    timestamp: float
    sender: Optional[str] = None

class WorkerActor:
    def __init__(self, worker_id: str):
        self.worker_id = worker_id
        self.task_count = 0
        self.failure_probability = 0.1
        self.is_healthy = True
        self.status = ActorStatus.IDLE
        self.message_queue = asyncio.Queue()
        self.actor_thread = None
        self.running = False
        self.lock = threading.Lock()
        self.last_activity = time.time()
        self.supervisor_reference = None # Added for supervisor reference
        print(f"🚀 Worker Actor {worker_id} inicializado")

    def start(self):
        """Inicia el actor en un hilo separado"""
        if not self.running:
            self.running = True
            self.actor_thread = threading.Thread(target=self._actor_loop, daemon=True)
            self.actor_thread.start()
            print(f"🔄 Worker Actor {self.worker_id} iniciado")

    def stop(self):
        """Detiene el actor"""
        self.running = False
        if self.actor_thread:
            self.actor_thread.join(timeout=5)
        print(f"⏹️ Worker Actor {self.worker_id} detenido")

    def _actor_loop(self):
        """Loop principal del actor"""
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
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
                    print(f"❌ Error en Worker Actor {self.worker_id}: {e}")
                    self.status = ActorStatus.FAILED
                    self.is_healthy = False
        finally:
            loop.close()

    def _process_message(self, message: ActorMessage):
        """Procesa un mensaje recibido"""
        try:
            self.status = ActorStatus.BUSY
            self.last_activity = time.time()
            
            if message.message_type == "process_task":
                result = self._process_task(message.data)
                # Enviar resultado de vuelta al supervisor
                self._send_result_to_supervisor(result, message.data.get("supervisor_id"))
                print(f"✅ Worker {self.worker_id} procesó tarea: {result}")
            elif message.message_type == "get_status":
                result = self.get_status()
                print(f"📊 Worker {self.worker_id} status: {result}")
            elif message.message_type == "set_failure_probability":
                self.failure_probability = message.data.get("probability", 0.1)
                print(f"⚙️ Worker {self.worker_id} failure probability set to: {self.failure_probability}")
            
            self.status = ActorStatus.IDLE
            
        except Exception as e:
            print(f"❌ Error procesando mensaje en Worker {self.worker_id}: {e}")
            self.status = ActorStatus.FAILED
            self.is_healthy = False

    def _send_result_to_supervisor(self, result: Dict[str, Any], supervisor_id: Optional[str] = None):
        """Envía el resultado de vuelta al supervisor"""
        if not supervisor_id:
            print(f"⚠️ Worker {self.worker_id}: No supervisor_id para enviar resultado")
            return
        
        try:
            # Crear mensaje de resultado para el supervisor
            result_message = {
                "task_id": result.get("task_id"),
                "worker_id": self.worker_id,
                "result": result.get("result"),
                "task_type": result.get("task_type"),
                "task_count": result.get("task_count"),
                "timestamp": result.get("timestamp")
            }
            
            # Enviar mensaje directamente al supervisor
            if hasattr(self, 'supervisor_reference') and self.supervisor_reference:
                # Crear el mensaje del supervisor
                from .supervisor_actor import SupervisorMessage
                supervisor_message = SupervisorMessage(
                    message_id=str(uuid.uuid4()),
                    message_type="worker_result",
                    data=result_message,
                    timestamp=time.time(),
                    sender=self.worker_id
                )
                
                # Enviar al supervisor usando el loop del supervisor
                if hasattr(self.supervisor_reference, '_loop') and self.supervisor_reference._loop:
                    future = asyncio.run_coroutine_threadsafe(
                        self.supervisor_reference.message_queue.put(supervisor_message), 
                        self.supervisor_reference._loop
                    )
                    future.result()
                    print(f"📤 Worker {self.worker_id} envió resultado al supervisor {supervisor_id}")
                else:
                    print(f"⚠️ Worker {self.worker_id}: Loop del supervisor no disponible")
            else:
                print(f"⚠️ Worker {self.worker_id}: No hay referencia al supervisor")
            
        except Exception as e:
            print(f"❌ Error enviando resultado al supervisor: {e}")

    def send_message(self, message_type: str, data: Any, sender: Optional[str] = None) -> str:
        """Envía un mensaje al actor"""
        message_id = str(uuid.uuid4())
        message = ActorMessage(
            message_id=message_id,
            message_type=message_type,
            data=data,
            timestamp=time.time(),
            sender=sender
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

    def _process_task(self, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """Procesa una tarea específica"""
        task_type = task_data.get("type")
        data = task_data.get("data")
        task_id = task_data.get("task_id", "unknown")
        
        # Simular fallo aleatorio
        if random.random() < self.failure_probability:
            raise Exception(f"Simulated failure in worker {self.worker_id}")
        
        result = None
        if task_type == "sum":
            if isinstance(data, list):
                result = sum(data)
            else:
                result = data
        elif task_type == "string_process":
            if isinstance(data, str):
                result = data.upper() + " - processed by " + self.worker_id
            else:
                result = str(data) + " - processed by " + self.worker_id
        elif task_type == "multiply":
            if isinstance(data, list) and len(data) >= 2:
                result = data[0] * data[1]
            else:
                result = data
        else:
            result = f"Unknown task type: {task_type}, data: {data}"
        
        self.task_count += 1
        
        return {
            "task_id": task_id,
            "worker_id": self.worker_id,
            "task_type": task_type,
            "result": result,
            "task_count": self.task_count,
            "timestamp": time.time()
        }

    def get_status(self) -> Dict[str, Any]:
        """Obtiene el estado actual del worker"""
        return {
            "worker_id": self.worker_id,
            "status": self.status.value,
            "is_healthy": self.is_healthy,
            "task_count": self.task_count,
            "failure_probability": self.failure_probability,
            "last_activity": self.last_activity
        }

    def reset_failure_probability(self, probability: float = 0.1):
        """Resetea la probabilidad de fallo"""
        self.failure_probability = probability
        print(f"🔄 Worker {self.worker_id} failure probability reset to: {probability}")

    def restart(self):
        """Reinicia el worker"""
        print(f"🔄 Reiniciando Worker Actor {self.worker_id}")
        self.status = ActorStatus.RESTARTING
        self.is_healthy = True
        self.task_count = 0
        self.failure_probability = 0.1
        self.status = ActorStatus.IDLE
        self.last_activity = time.time()
        print(f"✅ Worker Actor {self.worker_id} reiniciado exitosamente")

    def set_supervisor_reference(self, supervisor):
        """Establece una referencia al supervisor para poder enviar mensajes"""
        self.supervisor_reference = supervisor
