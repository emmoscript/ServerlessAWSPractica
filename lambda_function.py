"""
AWS Lambda Function para Actor Model Serverless
Entry point para el despliegue en AWS Lambda
"""

import os
import sys
import json
import logging

# Configurar logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Agregar el directorio src al path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

# Importar la aplicación FastAPI
from src.main import app, handler

def lambda_handler(event, context):
    """
    Handler principal para AWS Lambda.
    
    Args:
        event: Evento de AWS Lambda
        context: Contexto de AWS Lambda
        
    Returns:
        Respuesta HTTP
    """
    try:
        logger.info(f"Evento recibido: {json.dumps(event)}")
        
        # Usar Mangum para manejar la conversión entre API Gateway y FastAPI
        response = handler(event, context)
        
        logger.info(f"Respuesta enviada: {json.dumps(response)}")
        return response
        
    except Exception as e:
        logger.error(f"Error en lambda_handler: {str(e)}")
        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Headers": "Content-Type",
                "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS"
            },
            "body": json.dumps({
                "error": "Error interno del servidor",
                "message": str(e),
                "timestamp": context.get_remaining_time_in_millis()
            })
        }

# Para testing local
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
