Qué es: Framework open-source creado por Affaan Mustafa que envuelve Claude Code (y también funciona con Cursor, Codex, OpenCode, Gemini, Zed, GitHub Copilot) con una capa de agentes especializados, skills, hooks, reglas y memoria persistente entre sesiones. Nació de un hackathon de Anthropic ganado en 2025 y hoy tiene más de 200K estrellas en GitHub.
Qué incluye (números actuales, según GitHub):
~66 agentes especializados (planner, arquitecto, code reviewer, security reviewer, etc.)
~268 skills (patrones por lenguaje, TDD, frameworks como Django/Next.js, ML engineering)
~84 comandos slash
Un scanner de seguridad llamado AgentShield con +1200 tests (detecta secretos, inyección, vulnerabilidades en configs MCP, hooks y agentes)
Sistema de "instincts": aprende patrones de tus sesiones con scoring de confianza y los puede evolucionar en skills reusables
Cómo se instala (resumen):
/plugin marketplace add https://github.com/affaan-m/everything-claude-code
/plugin install everything-claude-code@everything-claude-code
Clonar el repo y correr ./install.sh --profile full (o con perfil específico por lenguaje)
Advertencia importante que la comunidad repite: instalar solo desde fuentes oficiales (repo de GitHub affaan-m/ECC, paquetes npm ecc-universal/ecc-agentshield, o el slug oficial del plugin), porque hay mirrors/re-uploads no oficiales que podrían contener malware.
Si 
ie, puedo intentar el fetch directo si me pasas el enlace sin los parámetros de tracking (?mcp_token=...&fbclid=...), a veces eso ayuda a que la herramienta lo acepte.