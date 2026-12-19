# Frameworks para Agentes

## Comparativa rápida

| Framework | Lenguaje | Ideal para | Pros | Contras |
|-----------|----------|------------|------|---------|
| **LangChain** | Python | Prototipado rápido | Gran ecosistema, muchas integraciones | Curva de aprendizaje, abstracción pesada |
| **LangGraph** | Python | Flujos complejos con estado | Control granular, ciclos | Más código boilerplate |
| **CrewAI** | Python | Equipos de agentes | Fácil de usar, roles claros | Menos flexible |
| **AutoGen** | Python | Multi-agente conversacional | Microsoft, buena para debugging | Configuración verbosa |
| **OpenAI Agents SDK** | Python | Agentes simples con OpenAI | Sencillo, first-party | Solo OpenAI |
| **Semantic Kernel** | C#/Python | Enterprise .NET | Integración Microsoft 365 | Ecosistema menor |

## LangChain — El más usado
```python
from langchain.agents import create_react_agent
from langchain.tools import Tool

tools = [Tool(name="nmap", func=run_nmap, description="...")]
agent = create_react_agent(llm, tools)
```

## LangGraph — Control total
```python
from langgraph.graph import StateGraph

graph = StateGraph(AgentState)
graph.add_node("scan", scan_node)
graph.add_node("analyze", analyze_node)
graph.add_edge("scan", "analyze")
```
Ideal para flujos condicionales y loops con estado.

## CrewAI — Fácil y rápido
```python
from crewai import Agent, Task, Crew

recon = Agent(role="Recon Expert", tools=[nmap, gobuster])
exploit = Agent(role="Exploit Specialist", tools=[searchsploit])

task = Task(description="Escanea y explota 10.10.10.1")
crew = Crew(agents=[recon, exploit], tasks=[task])
crew.kickoff()
```

## Criterios de elección para ciberseguridad
- **Ligero** → CrewAI o LangChain mínimo
- **Control** → LangGraph
- **Offline/local** → Cualquiera con Ollama
- **Multi-agente** → CrewAI o AutoGen

> [[Multi-Agente]] → Cómo coordinar varios agentes.
