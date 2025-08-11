#!/usr/bin/env python3
"""
Script de demostración de operaciones del Actor Model Serverless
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
    print("\n" + "=" * 70)
    print(f" {title}")
    print("=" * 70)

def print_section(title: str):
    """Imprime una sección"""
    print(f"\n--- {title} ---")

def initialize_system():
    """Inicializa el sistema de actores"""
    print_section("INICIALIZACIÓN DEL SISTEMA")
    try:
        response = requests.post(f"{BASE_URL}/initialize", json={})
        if response.status_code == 200:
            result = response.json()
            print(f"Status: {response.status_code}")
            print(f"Message: {result.get('message')}")
            print(f"Workers Created: {result.get('workers_created')}")
            return True
        else:
            print(f"Error: {response.status_code}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_sum_operation():
    """Prueba la operación de suma"""
    print_section("OPERACIÓN: SUMA DE NÚMEROS")
    print("Enviando: [10, 20, 30, 40, 50]")
    print("Operación esperada: 10 + 20 + 30 + 40 + 50 = 150")
    
    task_data = {
        "task_id": "sum-demo-001",
        "type": "sum",
        "data": [10, 20, 30, 40, 50]
    }
    
    try:
        response = requests.post(f"{BASE_URL}/task", json=task_data)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Task ID: {result.get('task_id')}")
            print(f"Status: {result.get('status')}")
            print(f"Worker ID: {result.get('worker_id')}")
            print(f"Result: {result.get('result')}")
            print(f"Timestamp: {result.get('timestamp')}")
            return True
        else:
            print(f"Error: {response.status_code}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_string_operation():
    """Prueba la operación de procesamiento de strings"""
    print_section("OPERACIÓN: PROCESAMIENTO DE STRINGS")
    print("Enviando: 'hello world'")
    print("Operación esperada: Convertir a mayúsculas y agregar metadatos")
    
    task_data = {
        "task_id": "string-demo-001",
        "type": "string_process",
        "data": "hello world"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/task", json=task_data)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Task ID: {result.get('task_id')}")
            print(f"Status: {result.get('status')}")
            print(f"Worker ID: {result.get('worker_id')}")
            print(f"Result: {result.get('result')}")
            print(f"Timestamp: {result.get('timestamp')}")
            return True
        else:
            print(f"Error: {response.status_code}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_multiply_operation():
    """Prueba la operación de multiplicación"""
    print_section("OPERACIÓN: MULTIPLICACIÓN")
    print("Enviando: [7, 8]")
    print("Operación esperada: 7 * 8 = 56")
    
    task_data = {
        "task_id": "multiply-demo-001",
        "type": "multiply",
        "data": [7, 8]
    }
    
    try:
        response = requests.post(f"{BASE_URL}/task", json=task_data)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Task ID: {result.get('task_id')}")
            print(f"Status: {result.get('status')}")
            print(f"Worker ID: {result.get('worker_id')}")
            print(f"Result: {result.get('result')}")
            print(f"Timestamp: {result.get('timestamp')}")
            return True
        else:
            print(f"Error: {response.status_code}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_batch_operations():
    """Prueba múltiples operaciones en lote"""
    print_section("OPERACIONES EN LOTE")
    print("Enviando múltiples operaciones simultáneamente:")
    print("1. Suma: [1, 2, 3, 4, 5] = 15")
    print("2. String: 'hello world' = HELLO WORLD + metadatos")
    print("3. Multiplicación: [6, 9] = 54")
    
    batch_data = {
        "batch_id": "operations-batch-001",
        "tasks": [
            {"task_id": "batch-sum", "type": "sum", "data": [1, 2, 3, 4, 5]},
            {"task_id": "batch-string", "type": "string_process", "data": "hello world"},
            {"task_id": "batch-multiply", "type": "multiply", "data": [6, 9]}
        ]
    }
    
    try:
        response = requests.post(f"{BASE_URL}/tasks/batch", json=batch_data)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Batch ID: {result.get('batch_id')}")
            print(f"Total Tasks: {result.get('total_tasks')}")
            print(f"Successful Tasks: {result.get('successful_tasks')}")
            print(f"Failed Tasks: {result.get('failed_tasks')}")
            print(f"Processing Time: {result.get('processing_time'):.3f} seconds")
            
            print("\nResultados individuales:")
            for i, task_result in enumerate(result.get('results', []), 1):
                print(f"  Tarea {i}: {task_result.get('task_id')} - Status: {task_result.get('status')}")
            
            return True
        else:
            print(f"Error: {response.status_code}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_complex_operations():
    """Prueba operaciones más complejas"""
    print_section("OPERACIONES COMPLEJAS")
    print("Enviando operaciones con datos más complejos:")
    print("1. Suma de números grandes: [100, 200, 300, 400, 500]")
    print("2. String largo: 'este es un texto muy largo para procesar'")
    print("3. Multiplicación de números grandes: [25, 30]")
    
    batch_data = {
        "batch_id": "complex-batch-001",
        "tasks": [
            {"task_id": "complex-sum", "type": "sum", "data": [100, 200, 300, 400, 500]},
            {"task_id": "complex-string", "type": "string_process", "data": "este es un texto muy largo para procesar"},
            {"task_id": "complex-multiply", "type": "multiply", "data": [25, 30]}
        ]
    }
    
    try:
        response = requests.post(f"{BASE_URL}/tasks/batch", json=batch_data)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Batch ID: {result.get('batch_id')}")
            print(f"Total Tasks: {result.get('total_tasks')}")
            print(f"Successful Tasks: {result.get('successful_tasks')}")
            print(f"Failed Tasks: {result.get('failed_tasks')}")
            print(f"Processing Time: {result.get('processing_time'):.3f} seconds")
            
            print("\nResultados esperados:")
            print("  Suma: 100 + 200 + 300 + 400 + 500 = 1500")
            print("  String: 'ESTE ES UN TEXTO MUY LARGO PARA PROCESAR' + metadatos")
            print("  Multiplicación: 25 * 30 = 750")
            
            return True
        else:
            print(f"Error: {response.status_code}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    """Función principal de demostración de operaciones"""
    print_header("DEMOSTRACIÓN DE OPERACIONES: MODELO DE ACTORES SERVERLESS")
    print("Universidad Iberoamericana - UNIBE")
    print("Actividad Semana 14: Programación Paralela y Distribuida")
    print(f"API Endpoint: {BASE_URL}")
    print(f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Inicializar sistema
    if not initialize_system():
        print("Error: No se pudo inicializar el sistema")
        return
    
    # Lista de pruebas de operaciones
    operations = [
        ("Suma de Números", test_sum_operation),
        ("Procesamiento de Strings", test_string_operation),
        ("Multiplicación", test_multiply_operation),
        ("Operaciones en Lote", test_batch_operations),
        ("Operaciones Complejas", test_complex_operations)
    ]
    
    # Ejecutar pruebas
    results = []
    for op_name, op_func in operations:
        print(f"\nEjecutando: {op_name}")
        success = op_func()
        results.append((op_name, success))
        time.sleep(1)  # Pausa entre operaciones
    
    # Resumen final
    print_header("RESUMEN DE OPERACIONES")
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    print(f"Total de operaciones: {total}")
    print(f"Operaciones exitosas: {passed}")
    print(f"Operaciones fallidas: {total - passed}")
    print(f"Tasa de éxito: {passed/total:.1%}")
    
    if passed == total:
        print("\nRESULTADO: Todas las operaciones se ejecutaron correctamente.")
        print("El sistema de actores está procesando operaciones matemáticas y de texto exitosamente.")
    else:
        print("\nRESULTADO: Algunas operaciones fallaron.")
        print("Revisar la configuración del sistema.")
    
    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()
