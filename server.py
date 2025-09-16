#!/usr/bin/env python3
"""
MCP Simple - Versión para Railway
"""

from flask import Flask, request, jsonify, make_response
from flask_cors import CORS
import json
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# CORS configurado para Railway
CORS(app, resources={
    r"/*": {
        "origins": "*",
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization", "X-Requested-With"]
    }
})

@app.before_request
def handle_preflight():
    if request.method == "OPTIONS":
        response = make_response()
        response.headers.add("Access-Control-Allow-Origin", "*")
        response.headers.add('Access-Control-Allow-Headers', "*")
        response.headers.add('Access-Control-Allow-Methods', "*")
        return response

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

@app.route('/', methods=['GET'])
def home():
    return {
        "status": "MCP Running on Railway",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "mcp": "/mcp"
        }
    }

@app.route('/health', methods=['GET'])
def health():
    return {"status": "ok", "platform": "Railway"}

@app.route('/mcp', methods=['POST', 'OPTIONS'])
def handle_mcp():
    """Endpoint MCP para Railway"""
    
    if request.method == 'OPTIONS':
        return '', 200
    
    try:
        data = request.get_json(force=True)
    except:
        return jsonify({
            "jsonrpc": "2.0",
            "id": None,
            "error": {"code": -32700, "message": "Parse error"}
        }), 400
    
    logger.info(f"MCP Request: {data}")
    
    method = data.get('method', '')
    request_id = data.get('id', 1)
    
    response_data = {"jsonrpc": "2.0", "id": request_id}
    
    try:
        if method == "initialize":
            response_data["result"] = {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "mcp-railway", "version": "1.0.0"}
            }
        
        elif method == "tools/list":
            response_data["result"] = {
                "tools": [
                    {
                        "name": "saludo",
                        "description": "Dice hola desde Railway cloud",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "nombre": {"type": "string", "description": "Tu nombre"}
                            },
                            "required": ["nombre"]
                        }
                    },
                    {
                        "name": "suma", 
                        "description": "Suma dos números en la nube",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "a": {"type": "number", "description": "Primer número"},
                                "b": {"type": "number", "description": "Segundo número"}
                            },
                            "required": ["a", "b"]
                        }
                    },
                    {
                        "name": "info_servidor",
                        "description": "Información del servidor Railway",
                        "inputSchema": {
                            "type": "object",
                            "properties": {},
                            "required": []
                        }
                    }
                ]
            }
        
        elif method == "tools/call":
            tool_name = data.get('params', {}).get('name', '')
            arguments = data.get('params', {}).get('arguments', {})
            
            if tool_name == "saludo":
                nombre = arguments.get('nombre', 'Desconocido')
                result_text = f"¡Hola {nombre}! Saludos desde Railway cloud!"
            
            elif tool_name == "suma":
                a = arguments.get('a', 0)
                b = arguments.get('b', 0)
                result_text = f"Suma en Railway: {a} + {b} = {a + b}"
            
            elif tool_name == "info_servidor":
                result_text = f"""Información del servidor:
- Plataforma: Railway
- Runtime: Python Flask
- Status: Funcionando
- Región: {os.environ.get('RAILWAY_REGION', 'unknown')}"""
            
            else:
                result_text = f"Herramienta '{tool_name}' no encontrada"
            
            response_data["result"] = {
                "content": [{"type": "text", "text": result_text}]
            }
        
        else:
            response_data["error"] = {
                "code": -32601,
                "message": f"Método '{method}' no implementado"
            }
    
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        response_data["error"] = {
            "code": -32603,
            "message": f"Error interno: {str(e)}"
        }
    
    logger.info(f"MCP Response: {response_data}")
    return jsonify(response_data)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    logger.info(f"Servidor iniciado en puerto {port}")
    app.run(host='0.0.0.0', port=port, debug=False)