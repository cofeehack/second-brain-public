# Proyectos Prácticos

> Bitácora de agentes que construyas. Cada proyecto es una iteración.

---

## Proyecto 1: Asistente de Reconocimiento
**Objetivo**: Agente simple que ejecuta nmap + gobuster y resume resultados.

- [ ] Definir tools (nmap, gobuster)
- [ ] Implementar loop ReAct básico
- [ ] Probar con máquina HTB
- [ ] Agregar parseo de resultados
- [ ] Refinar prompt

## Proyecto 2: Agente Exploit Suggester
**Objetivo**: Dado un servicio + versión, busca exploits y recomienda.

- [ ] Integrar searchsploit
- [ ] Agregar base de datos local de CVEs
- [ ] Implementar RAG con descripciones de exploits
- [ ] Probar en máquinas vulnerables

## Proyecto 3: Equipo Multi-Agente HTB
**Objetivo**: 3 agentes (Recon, Exploit, Report) trabajando juntos.

- [ ] Diseñar arquitectura supervisor
- [ ] Implementar comunicación entre agentes
- [ ] Probar ciclo completo en una máquina
- [ ] Generar reporte automático en markdown

## Proyecto 4: Agente con Memoria Persistente
**Objetivo**: El agente recuerda máquinas anteriores, técnicas usadas y resultados.

- [ ] Configurar BD vectorial ligera (Chroma/FAISS)
- [ ] Implementar save/recall de sesiones
- [ ] Indexar writeups propios
- [ ] Sugerir técnicas basadas en éxito pasado

## Proyecto 5: Firewall Humano — Defensa con Agentes
**Objetivo**: Agente que monitorea logs y responde a incidentes.

- [ ] Conectar a syslog/auditd
- [ ] Implementar detección de patrones anómalos
- [ ] Acciones automáticas (bloquear IP, matar proceso)
- [ ] Reporte diario de eventos

---

## Templates de notas para cada proyecto
```markdown
# Proyecto: [Nombre]

## Objetivo
...

## Setup
- Framework:
- LLM:
- Tools:

## Log
- [ ] Paso 1
- [ ] Paso 2

## Resultados
...

## Lecciones aprendidas
...
```
