# MCP Simple - Railway Deploy

MCP (Model Context Protocol) server simple deployado en Railway.

## Endpoints

- `/` - Información del servidor
- `/health` - Health check
- `/mcp` - Endpoint MCP principal

## Herramientas disponibles

1. **saludo** - Dice hola con tu nombre
2. **suma** - Suma dos números
3. **info_servidor** - Información del servidor

## Deploy en Railway

1. Fork este repositorio
2. Conectar a Railway.app
3. Deploy automático
4. Usar URL en Claude Desktop

## Configuración Claude Desktop
```json
{
  "mcpServers": {
    "mcp-railway": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-fetch",
        "https://TU_URL_RAILWAY.railway.app/mcp"
      ]
    }
  }
}