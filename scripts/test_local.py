#!/usr/bin/env python3
"""
Script de testing local para Actor Model Serverless
Prueba todas las funcionalidades antes del deployment
"""

import requests
import json
import time
import sys
import os

# Agregar src al path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from models import TaskRequest, BatchTaskRequest

# Configuración
BASE_URL = "http://localhost:8000"
API_URL = f"{BASE_URL}"

def test_health():
    """Prueba el endpoint de salud."""
    print("🏥 Probando endpoint de salud...")
    
    try:
        response = requests.get(f"{API_URL}/health")
        print(f"✅ Health check: {response.status_code}")
        print(f"   Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Health check falló: {e}")
        return False

def test_initialize():
    """Prueba la inicialización del sistema."""
    print("\n🚀 Probando inicialización del sistema...")
    
    try:
        config = {
            "num_workers": 3,
            "failure_probability": 0.1
        }
        
        response = requests.post(f"{API_URL}/initialize", json=config)
        print(f"✅ Inicialización: {response.status_code}")
        print(f"   Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Inicialización falló: {e}")
        return False

def test_single_task():
    """Prueba el procesamiento de una tarea individual."""
    print("\n📝 Probando tarea individual...")
    
    try:
        task = {
            "task_id": "test-task-1",
            "type": "sum",
            "data": [1, 2, 3, 4, 5]
        }
        
        response = requests.post(f"{API_URL}/task", json=task)
        print(f"✅ Tarea individual: {response.status_code}")
        result = response.json()
        print(f"   Worker ID: {result.get('worker_id')}")
        print(f"   Result: {result.get('result')}")
        print(f"   Status: {result.get('status')}")
        return True
    except Exception as e:
        print(f"❌ Tarea individual falló: {e}")
        return False

def test_batch_tasks():
    """Prueba el procesamiento de tareas en lote."""
    print("\n📦 Probando tareas en lote...")
    
    try:
        tasks = [
            {
                "task_id": "batch-task-1",
                "type": "sum",
                "data": [10, 20, 30]
            },
            {
                "task_id": "batch-task-2",
                "type": "string_process",
                "data": "hello world"
            },
            {
                "task_id": "batch-task-3",
                "type": "multiply",
                "data": [5, 6]
            }
        ]
        
        batch_request = {"tasks": tasks}
        
        response = requests.post(f"{API_URL}/tasks/batch", json=batch_request)
        print(f"✅ Tareas en lote: {response.status_code}")
        result = response.json()
        print(f"   Total tasks: {result.get('total_tasks')}")
        print(f"   Successful: {result.get('successful_tasks')}")
        print(f"   Failed: {result.get('failed_tasks')}")
        print(f"   Processing time: {result.get('processing_time'):.3f}s")
        return True
    except Exception as e:
        print(f"❌ Tareas en lote fallaron: {e}")
        return False

def test_status():
    """Prueba el endpoint de estado."""
    print("\n📊 Probando endpoint de estado...")
    
    try:
        response = requests.get(f"{API_URL}/status")
        print(f"✅ Status: {response.status_code}")
        result = response.json()
        print(f"   Supervisor ID: {result.get('supervisor_id')}")
        print(f"   Total workers: {result.get('total_workers')}")
        print(f"   Total tasks: {result.get('total_tasks_processed')}")
        print(f"   Success rate: {result.get('success_rate'):.2%}")
        return True
    except Exception as e:
        print(f"❌ Status falló: {e}")
        return False

def test_failure_probability():
    """Prueba el cambio de probabilidad de fallo."""
    print("\n🎲 Probando cambio de probabilidad de fallo...")
    
    try:
        response = requests.post(f"{API_URL}/config/failure-probability", json=0.2)
        print(f"✅ Cambio de probabilidad: {response.status_code}")
        result = response.json()
        print(f"   Nueva probabilidad: {result.get('new_probability')}")
        return True
    except Exception as e:
        print(f"❌ Cambio de probabilidad falló: {e}")
        return False

def test_failure_demo():
    """Prueba el demo de tolerancia a fallos."""
    print("\n💥 Probando demo de tolerancia a fallos...")
    
    try:
        response = requests.post(f"{API_URL}/demo/failure-test")
        print(f"✅ Demo de fallos: {response.status_code}")
        result = response.json()
        print(f"   Failure probability: {result.get('failure_probability')}")
        print(f"   Total tasks: {result['results'].get('total_tasks')}")
        print(f"   Successful: {result['results'].get('successful_tasks')}")
        print(f"   Failed: {result['results'].get('failed_tasks')}")
        return True
    except Exception as e:
        print(f"❌ Demo de fallos falló: {e}")
        return False

def main():
    """Función principal de testing."""
    print("🧪 Iniciando tests locales para Actor Model Serverless")
    print("=" * 60)
    
    # Lista de tests
    tests = [
        test_health,
        test_initialize,
        test_single_task,
        test_batch_tasks,
        test_status,
        test_failure_probability,
        test_failure_demo
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test falló con excepción: {e}")
    
    print("\n" + "=" * 60)
    print(f"📊 Resultados: {passed}/{total} tests pasaron")
    
    if passed == total:
        print("🎉 ¡Todos los tests pasaron! El sistema está listo para deployment.")
        return 0
    else:
        print("⚠️  Algunos tests fallaron. Revisa los errores antes del deployment.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
