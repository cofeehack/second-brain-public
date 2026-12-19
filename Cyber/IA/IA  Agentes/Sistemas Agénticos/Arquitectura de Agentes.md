# Arquitectura de Agentes

## El loop ReAct (Reasoning + Acting)
```
Observación → Pensamiento → Acción → Resultado → (loop)
```
1. El LLM recibe un objetivo + contexto
2. Decide qué hacer (pensamiento)
3. Ejecuta una acción (tool call)
4. Observa el resultado
5. Repite hasta completar

## Componentes de un agente
```
┌─────────────────────────────┐
│         Agent Core          │
│  ┌───────────┐ ┌─────────┐  │
│  │   LLM     │ │ Memoria │  │
│  └───────────┘ └─────────┘  │
│  ┌───────────┐ ┌─────────┐  │
│  │ Herram.   │ │  Plan   │  │
│  └───────────┘ └─────────┘  │
└─────────────────────────────┘
```

## Tipos de arquitecturas

### Simple (Tool-calling)
- Un solo LLM + tools
- Fácil de depurar
- Limitado en tareas complejas

### Planning-based
- El agente descompone el objetivo en sub-tareas
- Re-planifica si falla
- Ej: Tree-of-Thought, Plan & Solve

### Memoria
- **Short-term**: Context window (últimos mensajes)
- **Long-term**: Base de datos vectorial ([[Memoria y RAG]])
- **Working**: Estado actual de la tarea

## Orquestación
```
Supervisor
  ├── Agente Reconocimiento
  ├── Agente Explotación
  └── Agente Reporte
```
- **Centralizada**: Un supervisor coordina
- **Descentralizada**: Agentes se comunican entre sí ([[Multi-Agente]])

## Implementación mínima (pseudocódigo)
```python
while task_not_complete:
    thought = llm.think(state)
    action = llm.decide_action(thought)
    result = execute(action)
    state.update(result)
```

> [[Herramientas y Function Calling]] → Cómo el agente ejecuta acciones reales.
