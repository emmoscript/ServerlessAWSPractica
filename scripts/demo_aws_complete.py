#!/usr/bin/env python3
"""
Script de demostración completa para Actor Model Serverless
Incluye verificación de AWS y pruebas de la API
Universidad Iberoamericana - UNIBE
Actividad Semana 14: Modelo de Actores y Arquitecturas Serverless
"""
import requests
import json
import time
import subprocess
import sys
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

def run_aws_command(command: str) -> str:
    """Ejecuta un comando AWS y retorna el resultado"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout.strip()
    except Exception as e:
        return f"Error ejecutando comando AWS: {e}"

def verify_aws_deployment():
    """Verifica que el sistema esté realmente desplegado en AWS"""
    print_header("VERIFICACIÓN DE DESPLIEGUE EN AWS")
    print("Universidad Iberoamericana - UNIBE")
    print("Actividad Semana 14: Programación Paralela y Distribuida")
    print(f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    print_section("1. VERIFICANDO FUNCIÓN LAMBDA EN AWS")
    lambda_cmd = "aws lambda list-functions --query \"Functions[?contains(FunctionName, 'actor')].{Name:FunctionName,Runtime:Runtime,LastModified:LastModified}\" --output table"
    lambda_result = run_aws_command(lambda_cmd)
    print("Comando ejecutado:")
    print(f"  {lambda_cmd}")
    print("\nResultado:")
    print(lambda_result)
    
    print_section("2. VERIFICANDO API GATEWAY EN AWS")
    api_cmd = "aws apigateway get-rest-apis --query \"items[?contains(name, 'actor')].{Name:name,Id:id,Description:description}\" --output table"
    api_result = run_aws_command(api_cmd)
    print("Comando ejecutado:")
    print(f"  {api_cmd}")
    print("\nResultado:")
    print(api_result)
    
    print_section("3. VERIFICANDO STACK DE CLOUDFORMATION")
    stack_cmd = "aws cloudformation describe-stacks --stack-name actor-model-serverless-dev --query \"Stacks[0].{StackName:StackName,Status:StackStatus,CreationTime:CreationTime}\" --output table"
    stack_result = run_aws_command(stack_cmd)
    print("Comando ejecutado:")
    print(f"  {stack_cmd}")
    print("\nResultado:")
    print(stack_result)
    
    print_section("4. CONFIRMACIÓN DE URL DE API")
    print(f"API Gateway URL: {BASE_URL}")
    print("Esta URL es generada por AWS API Gateway y es única para nuestro despliegue.")
    
    return True

def test_health_check():
    """Prueba el endpoint de salud del sistema"""
    print_section("VERIFICACIÓN DE SALUD DEL SISTEMA")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status Code: {response.status_code}")
        result = response.json()
        print(f"Status: {result.get('status')}")
        print(f"Supervisor ID: {result.get('supervisor_status', {}).get('supervisor_id')}")
        print(f"Total Workers: {result.get('supervisor_status', {}).get('total_workers')}")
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

def show_aws_logs():
    """Muestra logs recientes de AWS CloudWatch"""
    print_section("LOGS DE AWS CLOUDWATCH")
    print("Comando para ver logs en tiempo real:")
    print("aws logs tail /aws/lambda/actor-model-serverless-dev-actorModelAPI --follow")
    print("\nComando para ver logs recientes:")
    logs_cmd = "aws logs describe-log-streams --log-group-name /aws/lambda/actor-model-serverless-dev-actorModelAPI --order-by LastEventTime --descending --max-items 1 --query 'logStreams[0].logStreamName' --output text"
    latest_log = run_aws_command(logs_cmd)
    print(f"Último log stream: {latest_log}")

def main():
    """Función principal de demostración completa"""
    
    # Verificar despliegue en AWS
    verify_aws_deployment()
    
    print_header("PRUEBAS DE FUNCIONALIDAD DEL SISTEMA")
    
    # Lista de pruebas a ejecutar
    tests = [
        ("Verificación de Salud", test_health_check),
        ("Inicialización del Sistema", test_initialize),
        ("Tareas en Lote", test_batch_tasks),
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
    
    # Mostrar información de logs
    show_aws_logs()
    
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
        print("El sistema de actores serverless está funcionando correctamente en AWS.")
    else:
        print("\nRESULTADO: Algunas pruebas fallaron.")
        print("Revisar la configuración del sistema.")
    
    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()
