# Memoria y RAG

## RAG (Retrieval-Augmented Generation)
El agente consulta una base de conocimiento antes de responder para mejorar precisión.

```
Pregunta → Embedding → Buscar en BD Vectorial → Contexto → LLM → Respuesta
```

## Componentes de RAG
| Componente | Ejemplo ligero |
|------------|---------------|
| Embeddings | all-MiniLM-L6-v2 (local, ~80MB) |
| Vector DB | Chroma, LanceDB, FAISS |
| Chunking | División de documentos en fragmentos |
| Retrieval | Búsqueda por similitud coseno |

## Memoria para agentes

### Tipos de memoria
```
Short-term (ventana de contexto)
       ↓
Working memory (estado actual de la tarea)
       ↓
Long-term (BD vectorial o archivos)
```

### Implementación mínima (archivos)
Para evitar dependencias pesadas, usa archivos markdown:
```python
import json, os

MEMORY_FILE = "memoria.json"

def save(key, value):
    mem = json.load(open(MEMORY_FILE)) if os.path.exists(MEMORY_FILE) else {}
    mem[key] = value
    json.dump(mem, open(MEMORY_FILE, "w"))

def recall(key):
    mem = json.load(open(MEMORY_FILE)) if os.path.exists(MEMORY_FILE) else {}
    return mem.get(key, None)
```

## Estrategias de retrieval
- **Simple**: Top-K por similitud
- **Hybrid**: Similitud + búsqueda por palabras clave
- **Reranking**: Reordenar resultados con segundo modelo
- **Contextual**: Incluir metadata (fecha, fuente, confianza)

## Para ciberseguridad
- Memoria de vulnerabilidades encontradas
- Historial de escaneos por objetivo
- Técnicas que funcionaron en máquinas similares
- Cheatsheets de comandos indexados

> [[Multi-Agente]] → Cómo agentes comparten memoria entre sí.
