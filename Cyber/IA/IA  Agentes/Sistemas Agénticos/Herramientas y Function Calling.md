# Herramientas y Function Calling

## ¿Qué es Function Calling?
El LLM devuelve una llamada a función estructurada en lugar de texto. El sistema ejecuta la función y devuelve el resultado al modelo.

## Estructura de una tool
```json
{
  "name": "nmap_scan",
  "description": "Ejecuta un escaneo nmap en un objetivo",
  "parameters": {
    "target": "string",
    "ports": "string",
    "flags": "string"
  }
}
```

## Tools comunes en ciberseguridad
| Tool | Propósito |
|------|-----------|
| `nmap` | Escaneo de puertos |
| `gobuster/ffuf` | Fuzzing de directorios |
| `curl` | Peticiones HTTP |
| `dig/nslookup` | Resolución DNS |
| `searchsploit` | Búsqueda de exploits |
| `python` | Scripting personalizado |
| `sqlmap` | Inyección SQL automatizada |

## Implementación en código
```python
tools = [
    {
        "name": "run_command",
        "description": "Ejecuta comando en terminal",
        "parameters": ["command"],
        "function": lambda cmd: subprocess.run(cmd, shell=True, capture_output=True)
    }
]

def agent_loop(prompt):
    response = llm.chat(prompt, tools=tools)
    if response.tool_call:
        result = execute_tool(response.tool_call)
        return agent_loop(f"Resultado: {result}")
    return response.text
```

## Buenas prácticas
1. **Sanitizar inputs** — Nunca pasar comandos sin validar
2. **Timeout** — Toda tool debe tener límite de tiempo
3. **Sandboxing** — Ejecutar tools en contenedores aislados ([[Seguridad en Agentes]])
4. **Logging** — Registrar todas las llamadas para auditoría

## Diferencias por framework
| Framework | Cómo define tools |
|-----------|------------------|
| OpenAI SDK | `tools` parameter en chat completion |
| LangChain | `@tool` decorator |
| CrewAI | `Tool` class |
| AutoGen | `register_function()` |

> [[Frameworks]] → Cómo cada framework implementa function calling.
