#!/usr/bin/env python3
"""
Script de demostración profesional para Actor Model Serverless
Universidad Iberoamericana - UNIBE
Actividad Semana 14: Modelo de Actores y Arquitecturas Serverless
"""
import requests
import json
import time
from typing import Dict, Any

# URL base de la API desplegada
BASE_URL = "https://y52n8kbjth.execute-api.us-east-1.amazonaws.com"

def print_header(title: str):
    """Imprime un encabezado limpio"""
    print("\n" + "=" * 60)
    print(f" {title}")
    print("=" * 60)

def print_section(title: str):
    """Imprime una sección"""
    print(f"\n--- {title} ---")

def test_health_check():
    """Prueba el endpoint de salud del sistema"""
    print_section("VERIFICACIÓN DE SALUD DEL SISTEMA")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_initialize():
    """Prueba la inicialización del sistema"""
    print_section("INICIALIZACIÓN DEL SISTEMA DE ACTORES")
    try:
        response = requests.post(f"{BASE_URL}/initialize", json={})
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Message: {result.get('message')}")
        print(f"Workers Created: {result.get('workers_created')}")
        print(f"Timestamp: {result.get('timestamp')}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_single_task():
    """Prueba el procesamiento de una tarea individual"""
    print_section("PROCESAMIENTO DE TAREA INDIVIDUAL")
    task_data = {
        "task_id": "demo-single-001",
        "type": "sum",
        "data": [10, 20, 30, 40, 50]
    }
    try:
        response = requests.post(f"{BASE_URL}/tasks/single", json=task_data)
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Task ID: {result.get('task_id')}")
        print(f"Status: {result.get('status')}")
        print(f"Worker ID: {result.get('worker_id')}")
        print(f"Timestamp: {result.get('timestamp')}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_batch_tasks():
    """Prueba el procesamiento de tareas en lote"""
    print_section("PROCESAMIENTO DE TAREAS EN LOTE")
    batch_data = {
        "batch_id": "demo-batch-001",
        "tasks": [
            {"task_id": "batch-1", "type": "sum", "data": [1, 2, 3, 4, 5]},
            {"task_id": "batch-2", "type": "string_process", "data": "hello world"},
            {"task_id": "batch-3", "type": "multiply", "data": [7, 8]}
        ]
    }
    try:
        response = requests.post(f"{BASE_URL}/tasks/batch", json=batch_data)
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Batch ID: {result.get('batch_id')}")
        print(f"Total Tasks: {result.get('total_tasks')}")
        print(f"Successful Tasks: {result.get('successful_tasks')}")
        print(f"Failed Tasks: {result.get('failed_tasks')}")
        print(f"Processing Time: {result.get('processing_time'):.3f} seconds")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_supervisor_status():
    """Prueba el estado del supervisor"""
    print_section("ESTADO DEL SUPERVISOR")
    try:
        response = requests.get(f"{BASE_URL}/stats")
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Supervisor ID: {result.get('supervisor_id')}")
        print(f"Total Workers: {result.get('total_workers')}")
        print(f"Total Tasks Processed: {result.get('total_tasks_processed')}")
        print(f"Failed Tasks: {result.get('failed_tasks')}")
        print(f"Success Rate: {result.get('success_rate'):.2%}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_failure_probability():
    """Prueba la configuración de probabilidad de fallo"""
    print_section("CONFIGURACIÓN DE PROBABILIDAD DE FALLO")
    try:
        response = requests.post(f"{BASE_URL}/config/failure-probability", params={"probability": 0.3})
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Message: {result.get('message')}")
        print(f"New Probability: {result.get('new_probability')}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_fault_tolerance():
    """Prueba la demostración de tolerancia a fallos"""
    print_section("DEMOSTRACIÓN DE TOLERANCIA A FALLOS")
    try:
        response = requests.post(f"{BASE_URL}/demo/failure-test")
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Message: {result.get('message')}")
        print(f"Failure Probability: {result.get('failure_probability')}")
        
        demo_results = result.get('results', {})
        print(f"Total Tasks in Demo: {demo_results.get('total_tasks')}")
        print(f"Successful Tasks: {demo_results.get('successful_tasks')}")
        print(f"Failed Tasks: {demo_results.get('failed_tasks')}")
        print(f"Demo Processing Time: {demo_results.get('processing_time'):.3f} seconds")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    """Función principal de demostración"""
    print_header("DEMOSTRACIÓN: MODELO DE ACTORES Y ARQUITECTURAS SERVERLESS")
    print("Universidad Iberoamericana - UNIBE")
    print("Actividad Semana 14: Programación Paralela y Distribuida")
    print(f"API Endpoint: {BASE_URL}")
    print(f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Lista de pruebas a ejecutar
    tests = [
        ("Verificación de Salud", test_health_check),
        ("Inicialización del Sistema", test_initialize),
        ("Tarea Individual", test_single_task),
        ("Tareas en Lote", test_batch_tasks),
        ("Estado del Supervisor", test_supervisor_status),
        ("Configuración de Fallo", test_failure_probability),
        ("Tolerancia a Fallos", test_fault_tolerance)
    ]
    
    # Ejecutar pruebas
    results = []
    for test_name, test_func in tests:
        print(f"\nEjecutando: {test_name}")
        success = test_func()
        results.append((test_name, success))
        time.sleep(1)  # Pausa entre pruebas
    
    # Resumen final
    print_header("RESUMEN DE LA DEMOSTRACIÓN")
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    print(f"Total de pruebas: {total}")
    print(f"Pruebas exitosas: {passed}")
    print(f"Pruebas fallidas: {total - passed}")
    print(f"Tasa de éxito: {passed/total:.1%}")
    
    if passed == total:
        print("\nRESULTADO: Todas las pruebas pasaron exitosamente.")
        print("El sistema de actores serverless está funcionando correctamente.")
    else:
        print("\nRESULTADO: Algunas pruebas fallaron.")
        print("Revisar la configuración del sistema.")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
