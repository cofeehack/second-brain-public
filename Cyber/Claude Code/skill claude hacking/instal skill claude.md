### SKILLS HACKING IA

| **RECURSO**                                                                                                                                                            | **LINK**                                                          |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| **HACER TU CÓDIGO MÁS SEGURO**                                                                                                                                         | https://github.com/cdmx-in/security-review?utm_source=chatgpt.com |
| **SKILL HACKEAR PÁGINAS WEB**                                                                                                                                          | https://github.com/elementalsouls/Claude-BugHunter                |
| **SKILL HACKEAR SERVIDORES**                                                                                                                                           | https://github.com/SnailSploit/claude-red                         |
| No busca explotar vulnerabilidades de manera ofensiva en servidores o redes externas, sino realizar una auditoría de código fuente profunda y metódica de forma local. | https://github.com/cloudflare/security-audit-skill/tree/main      |

____
![[Pasted image 20261022132657.png]]

*Sirve para iniciar la CLI de **Claude Code** desactivando completamente todas las confirmaciones de seguridad y solicitudes de permisos interactivas.*
~~~
claude --dangerously-skip-permissions
~~~



### PROGRAMA CIBERSEGURIDAD CHATGPT & CLAUDE

| **RECURSO** | **LINK**                                                           |
| ----------- | ------------------------------------------------------------------ |
| **CHATGPT** | https://openai.com/es-ES/form/enterprise-trusted-access-for-cyber/ |
| **CLAUDE**  | https://portal.anthropic.com/programs                              |





*Cuadro comparativo con las diferencias clave entre los tres repositorios orientados a agentes de IA y seguridad:*

| Característica                   | `cdmx-in/security-review`                                                                                            | `SnailSploit/claude-red`                                                                                                     | `elementalsouls/Claude-BugHunter`                                                                                                   |
| -------------------------------- | -------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| **Enfoque Principal**            | **Revisión de código y auditoría defensiva (SAST/SCA)** de tus propios repositorios y proyectos de desarrollo.       | **Red Teaming ofensivo general y avanzado** (ataques internos, infraestructura, evasión de EDR, exploits, AD).               | **Bug Bounty y pruebas ofensivas del perímetro externo** (web apps, APIs, plataformas cloud e identidades empresariales).           |
| **Volumen de Contenido**         | Enfocado en un paquete modular ligero o _skill_ única de revisión de seguridad y control de cambios.                 | Una biblioteca muy amplia (~130 habilidades previstas) orientada a operadores de red team y laboratorios de ataque.<br>      | Un ecosistema masivo de **83 skills y 15 comandos personalizados (`/hunt`, etc.)** enfocados en metodologías de HackerOne/Bugcrowd. |
| **Herramientas / Integraciones** | Automatiza escáneres estáticos y de secretos comunes en CI/CD (Semgrep, Gitleaks, Trivy, revisión de políticas RLS). | Metodologías puras de ataque y técnicas de explotación (SQLi, shellcode, evasión, Active Directory, redes inalámbricas).<br> | Basado en reportes reales divulgados (patrones de HackerOne), además de soporte de integración con Burp Suite (MCP).                |
| **¿Para qué se usa idealmente?** | Para responder a la pregunta _"¿Es seguro desplegar este código a producción?"_ haciendo auditoría estática.         | Para investigación de seguridad ofensiva avanzada, simulaciones de intrusión y preparación para certificaciones/CTFs.<br>    | Para buscar vulnerabilidades web de forma sistemática en programas de _bug bounty_ o pentests externos.                             |
