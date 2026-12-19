# Glosario y Cheatsheets

## Términos esenciales

| Término | Definición |
|---------|------------|
| **Agente** | Sistema autónomo que usa un LLM para decidir acciones |
| **Tool** | Función que el agente puede ejecutar |
| **Function Calling** | Capacidad del LLM de devolver llamadas estructuradas |
| **ReAct** | Reasoning + Acting loop |
| **RAG** | Retrieval-Augmented Generation |
| **Embedding** | Vector numérico que representa texto |
| **Context Window** | Máximo de tokens que el modelo procesa |
| **Fine-tuning** | Entrenamiento adicional del modelo para una tarea |
| **Agentic Loop** | Ciclo pensar → actuar → observar |
| **Multi-agente** | Sistema con varios agentes coordinados |

## Snippets reutilizables

### Tool wrapper genérico
```python
def make_tool(name, desc, func, params):
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": desc,
            "parameters": {
                "type": "object",
                "properties": {p: {"type": "string"} for p in params},
                "required": params
            }
        },
        "implementation": func
    }
```

### Parser de output estructurado
```python
import json, re

def parse_json(text):
    pattern = r"```(?:json)?\s*([\s\S]*?)```"
    match = re.search(pattern, text)
    if match:
        return json.loads(match.group(1))
    return json.loads(text)
```

### Simple RAG con archivos locales
```python
import os, json, hashlib

class FileMemory:
    def __init__(self, path="memory/"):
        os.makedirs(path, exist_ok=True)
        self.path = path

    def save(self, key, value):
        with open(f"{self.path}/{key}.json", "w") as f:
            json.dump({"key": key, "value": value}, f)

    def load(self, key):
        try:
            with open(f"{self.path}/{key}.json") as f:
                return json.load(f)["value"]
        except FileNotFoundError:
            return None

    def search(self, query):
        results = []
        for fname in os.listdir(self.path):
            with open(f"{self.path}/{fname}") as f:
                data = json.load(f)
                if query.lower() in str(data["value"]).lower():
                    results.append(data)
        return results
```

### Timeout para tools
```python
import signal

class TimeoutError(Exception): pass

def timeout_handler(signum, frame):
    raise TimeoutError("Tool excedió el tiempo límite")

def with_timeout(func, args=(), timeout=30):
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(timeout)
    try:
        return func(*args)
    finally:
        signal.alarm(0)
```

## Comandos rápidos
```bash
# Probar LLM local
ollama run llama3.2:3b "Hola"

# Embeddings con Ollama
curl http://localhost:11434/api/embeddings -d '{
  "model": "llama3.2:3b",
  "prompt": "texto a embebber"
}'

# Ver modelos instalados
ollama list
```
