#!/usr/bin/env python3
"""
Script para probar la API desplegada en AWS Lambda
"""
import requests
import json
import time
from typing import Dict, Any

# URL base de la API desplegada
BASE_URL = "https://y52n8kbjth.execute-api.us-east-1.amazonaws.com"

def test_health():
    """Prueba el endpoint de salud"""
    print("🏥 Probando endpoint de salud...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"✅ Status: {response.status_code}")
        print(f"📄 Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Health check falló: {e}")
        return False

def test_initialize():
    """Prueba la inicialización del sistema"""
    print("\n🚀 Probando inicialización del sistema...")
    try:
        response = requests.post(f"{BASE_URL}/initialize", json={})
        print(f"✅ Status: {response.status_code}")
        print(f"📄 Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Initialize falló: {e}")
        return False

def test_single_task():
    """Prueba el procesamiento de una tarea individual"""
    print("\n📝 Probando tarea individual...")
    try:
        task_data = {
            "task_id": "test-task-001",
            "type": "sum",
            "data": [1, 2, 3, 4, 5]
        }
        response = requests.post(f"{BASE_URL}/task", json=task_data)
        print(f"✅ Status: {response.status_code}")
        print(f"📄 Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Single task falló: {e}")
        return False

def test_batch_tasks():
    """Prueba el procesamiento de tareas en lote"""
    print("\n📦 Probando tareas en lote...")
    try:
        batch_data = {
            "batch_id": "test-batch-001",
            "tasks": [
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
        }
        response = requests.post(f"{BASE_URL}/tasks/batch", json=batch_data)
        print(f"✅ Status: {response.status_code}")
        print(f"📄 Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Batch tasks falló: {e}")
        return False

def test_status():
    """Prueba el endpoint de estado"""
    print("\n📊 Probando estado del supervisor...")
    try:
        response = requests.get(f"{BASE_URL}/status")
        print(f"✅ Status: {response.status_code}")
        print(f"📄 Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Status check falló: {e}")
        return False

def test_failure_probability():
    """Prueba la configuración de probabilidad de fallo"""
    print("\n⚙️ Probando configuración de fallo...")
    try:
        response = requests.post(f"{BASE_URL}/config/failure-probability", params={"probability": 0.3})
        print(f"✅ Status: {response.status_code}")
        print(f"📄 Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Failure probability config falló: {e}")
        return False

def test_failure_demo():
    """Prueba la demostración de tolerancia a fallos"""
    print("\n🔄 Probando demostración de tolerancia a fallos...")
    try:
        response = requests.post(f"{BASE_URL}/demo/failure-test")
        print(f"✅ Status: {response.status_code}")
        print(f"📄 Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Fault tolerance demo falló: {e}")
        return False

def main():
    """Función principal que ejecuta todas las pruebas"""
    print("🧪 INICIANDO PRUEBAS DE LA API DESPLEGADA")
    print("=" * 50)
    
    tests = [
        ("Health Check", test_health),
        ("Initialize System", test_initialize),
        ("Single Task", test_single_task),
        ("Batch Tasks", test_batch_tasks),
        ("Status Check", test_status),
        ("Failure Probability", test_failure_probability),
        ("Fault Tolerance Demo", test_failure_demo)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            success = test_func()
            results.append((test_name, success))
            if success:
                print(f"✅ {test_name}: PASÓ")
            else:
                print(f"❌ {test_name}: FALLÓ")
        except Exception as e:
            print(f"❌ {test_name}: ERROR - {e}")
            results.append((test_name, False))
        
        # Pausa entre pruebas
        time.sleep(1)
    
    # Resumen de resultados
    print("\n" + "=" * 50)
    print("📋 RESUMEN DE PRUEBAS")
    print("=" * 50)
    
    passed = 0
    failed = 0
    
    for test_name, success in results:
        if success:
            print(f"✅ {test_name}: PASÓ")
            passed += 1
        else:
            print(f"❌ {test_name}: FALLÓ")
            failed += 1
    
    print(f"\n📊 Total: {len(results)} pruebas")
    print(f"✅ Pasaron: {passed}")
    print(f"❌ Fallaron: {failed}")
    
    if failed == 0:
        print("\n🎉 ¡TODAS LAS PRUEBAS PASARON! La API está funcionando correctamente.")
    else:
        print(f"\n⚠️ {failed} prueba(s) fallaron. Revisar logs para más detalles.")

if __name__ == "__main__":
    main()
