# Multi-Agente

## ¿Por qué múltiples agentes?
- **Especialización**: Cada agente se enfoca en una tarea (recon, explotación, post-explotación)
- **Paralelismo**: Varios escaneos simultáneos
- **Resiliencia**: Si un agente falla, otros continúan

## Arquitecturas

### Supervisor (Orquestador)
```
┌──────────┐
│ Supervisor│ ← Define tareas y recibe resultados
├──────────┤
│  ┌────┐  │  ┌──────┐  ┌───────┐
│  │ Recon│  │ Exploit│  │ Report│
│  └────┘  │  └──────┘  └───────┘
└──────────┘
```

### Peer-to-peer
```
Agente A ←→ Agente B ←→ Agente C
```
Cada uno puede hablar con cualquier otro.

### Pipeline
```
Recon → Enumeración → Explotación → Post-explotación → Reporte
```
Cada agente pasa el resultado al siguiente.

## Comunicación entre agentes
- **Mensajes directos**: El supervisor envía tareas
- **Cola de mensajes**: RabbitMQ, Redis (para producción)
- **Archivos compartidos**: Para setups ligeros (JSON, markdown)
- **Memoria compartida**: [[Memoria y RAG]]

## Roles típicos en ciberseguridad
| Rol | Tareas |
|-----|--------|
| Recon | Nmap, subdominios, whois |
| Enumerador | Gobuster, whatweb, dirsearch |
| Exploit | Searchsploit, metasploit |
| Post-explotación | Privilege escalation, persistencia |
| Reportador | Documenta hallazgos en markdown |

## Implementación ligera
```python
class Agent:
    def __init__(self, name, role, tools):
        self.name = name
        self.role = role
        self.tools = tools

    def run(self, task):
        # Lógica del agente con LLM
        return result

class Supervisor:
    def __init__(self, agents):
        self.agents = agents

    def delegate(self, objective):
        for agent in self.agents:
            task = self.plan_for(agent, objective)
            result = agent.run(task)
            self.evaluate(result)
```

> [[Proyectos Prácticos]] → Construye tu primer equipo de agentes.
