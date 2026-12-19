
### Estimación de consumo de VRAM (Carga del modelo)



![[Pasted image 20260617171124.png|900]]


El estándar para código (Equilibrado): `qwen3-coder:30b`
**Hardware:** Necesitarás al menos **24GB - 32GB de memoria unificada** para ejecutarlo con buen rendimiento en una cuantización estándar.
___
***MACBOOK***
1. Para Automatización y Scripts de Hacking: `qwen3-coder:30b`
2. El Especialista en Seguridad: `mistral-nemo:12b` o                   ***Recomendado***              `mistral-small.` 24 B  https://ollama.com/library/mistral-small

A veces necesitas un modelo que entienda el contexto de seguridad sin ser tan "pesado" como los de 30B+.
En Bug Bounty, pasas mucho tiempo escribiendo scripts de Python, Bash o manipulando respuestas JSON/XML.

**Cuales son** los modelos muy bien afinados para seguir instrucciones precisas de seguridad y bugbounty  tienen un conocimiento muy amplio sobre la OWASP Top 10.

`1. Modelos de Código Abierto (Open-Weight) Especializados en Ciberseguridad`
Estos modelos se pueden ejecutar localmente para mantener la privacidad de los reportes y el código auditado (crucial en programas de bug bounty):


