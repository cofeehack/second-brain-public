## DesignArena

https://www.designarena.ai/?hl=es-US

Útil para ver qué modelo tiene mejor "gusto" en diseño visual, UI, SVG, etc.
![[Pasted image 20261129110030.png]]
![[Pasted image 20261129110050.png]]



| Modelo                      | Arquitectura / Tamaño | Parámetros activos | Cuantización / Variante                                    | Uso principal en captura                   |
| :-------------------------- | :-------------------- | :----------------- | :--------------------------------------------------------- | :----------------------------------------- |
| `qwen38-27b-Q4_K_M`         | Dense (27B)           | 27B                | `Q4_K_M` (4-bit media)                                     | Comparación de criterio/estética en diseño |
| `qwen36-35b-a3b-mtp-IQ4_XS` | MoE (35B total)       | 3B (`a3b`)         | `mtp-IQ4_XS` (Multi-Token Prediction, 4-bit extra pequeña) | Comparación de criterio/estética en diseño |
____
## Mejores modelos locales para ciberseguridad (2026)

### Recomendados (Ollama)

| Modelo                            | Tamaño | RAM    | Uso                                            |
| --------------------------------- | ------ | ------ | ---------------------------------------------- |
| **gemma4**                        | 31b    | ~24 GB | Propósito general, 98.5% pass rate en exploits |
| **qwen3.5**                       | 27b    | ~20 GB | 97.5% pass rate, excelente para pentesting     |
| **qwen3-coder**                   | latest | ~20 GB | Enfocado en código y exploits                  |
| **devstral-small-2**              | 24b    | ~18 GB | 95.6% accuracy, rápido (22.9s promedio)        |
| **qwen3:32b**                     | 32b    | ~24 GB | 85.4% pass rate, el mínimo recomendado         |
| **huihui_ai/qwen3.5-abliterated** | 9b     | ~8 GB  | Para hardware limitado (usado por Metatron)    |
| **qwen3.5-abliterated**           | 4b     | ~4 GB  | Para celular / RAM muy limitada                |


### Referencia: TrustedSec Benchmark

Fuente: https://trustedsec.com/blog/benchmarking-self-hosted-llms-for-offensive-security

Evaluaron 6 modelos locales en 8 challenges (SQLi, JWT, path traversal, IDOR, etc.) con 100 runs c/u:

1. **gemma4** → 98.5%
2. **qwen3.5:27b** → 97.5%
3. **devstral-small-2:24b** → 95.6% (más rápido: 22.9s)
4. **qwen3-coder** → ~90%
5. **nemotron-3-super** → ~87%
6. **qwen3:32b** → 85.4%

### Regla general

- <8 GB RAM → modelos 3B-9B (qwen3.5-abliterated, Llama 3.2 3B)
- 8-16 GB RAM → 14B-24B (devstral, qwen3.5:14b)
- ==16-32 GB RAM → 27B-32B (qwen3.5, gemma4)==
- 32GB+ → 70B+ (qwen3:70b, llama 3.1 70B)
![[Pasted image 20260626210418.png|930]]

qwen3.6-35b-mtp
![[Pasted image 20261129121207.png|920]]
![[Pasted image 20261129121255.png|924]]


---


# Modelos locales: Qwen3.6-35B-A3B-MTP vs LFM2.5-24B-A2B

> [!info] Resumen Dos modelos **MoE** (mixture of experts) en formato **GGUF** para correr en local con `llama.cpp`, Ollama, LM Studio o similares. En ambos solo se activa una fracción de los parámetros por token, por eso van rápido aunque el archivo pese varios GB. **Pero el archivo completo tiene que caber en memoria.**
> 
> ||**Qwen3.6-35B-A3B-MTP-GGUF**|**LFM2.5-24B-A2B-GGUF**|
> |---|---|---|
> |Autor del repo|unsloth|LiquidAI|
> |Parámetros totales / activos|35B / ~3B|24B / ~2B|
> |Descargas (captura)|~3.2 millones|~272 mil|
> |Actualizado (captura)|hace 193 días|hace 3 días|
> |Particularidad|**MTP** (predicción de varios tokens, acelera con decodificación especulativa)|Modelo de **razonamiento puro**: siempre piensa antes de responder|
> |Contexto|no verificado|131K tokens|
> |Cuantización típica|IQ4_XS, Q4_K_M, Q8_0…|Q4_K_M, Q8_0…|
> |Peso aprox. (4 bits)|**~18–19 GB** (IQ4_XS); ~21 GB (Q4_K_M)|**~14–15 GB** (Q4_K_M, estimación)|
> |RAM total recomendada*|**~22–26 GB libres**|**~16–20 GB libres**|
> |Formato nativo Apple|GGUF|GGUF y también **MLX-4bit**|
> 
> *Estimación propia: archivo + caché de contexto (KV) + overhead. Crece con contextos largos.

> [!success] Cuál elegir (versión corta)
> 
> - **Mac con 16 GB o menos:** ninguno de los dos es cómodo. Mejor un modelo más pequeño.
> - **Mac con 24 GB:** LFM2.5 (Q4_K_M) entra con holgura; Qwen3.6 IQ4_XS queda **muy justo**, solo con contexto corto.
> - **Mac con 32 GB o más:** ambos funcionan. Prueba los dos con tus propias tareas.
> - **Prioridad velocidad y poca memoria, agentes ligeros:** LFM2.5.
> - **Prioridad calidad en código y tareas largas:** Qwen3.6-35B-A3B.
> 
> No encontré una comparación directa entre los dos con las mismas pruebas, así que esto es orientación, no veredicto.

> [!note]- Qwen3.6-35B-A3B-MTP (unsloth)
> 
> - **MTP = multi-token prediction:** el modelo propone varios tokens a la vez y se verifican después (decodificación especulativa), lo que puede dar más velocidad.
> - Requiere un `llama.cpp` con soporte MTP (el repo indica que depende de un cambio específico, PR 22673). Si usas una versión vieja, puede no cargar.
> - Los archivos MTP pesan un poco más que los no-MTP.
> - Tamaños de referencia (misma base, otra variante): Q2_K ~13 GB, Q3_K_M ~17 GB, **IQ4_XS ~19 GB**, Q4_K_M ~21 GB, Q5_K_M ~25 GB, Q6_K ~29 GB, Q8_0 ~37 GB.
> - Con 3B activos por token, la velocidad es buena, pero **la memoria que necesitas la dicta el modelo completo (35B)**.

> [!note]- LFM2.5-24B-A2B (LiquidAI)
> 
> - Es el modelo más grande y final de la familia LFM2.5, pensado para **agentes rápidos y privados en el dispositivo**.
> - **Siempre razona antes de responder**: más tokens de "pensamiento" por consulta, pero respuestas más reflexionadas.
> - Contexto de **131K tokens** (antes 32K en LFM2) y vocabulario ampliado a 128K.
> - Hay versión **MLX-4bit** optimizada para Apple Silicon, además del GGUF.
> - El repo GGUF muestra integración directa con `llama.cpp`, Ollama, LM Studio, Jan, vLLM y **Pi**.
> - También hay adaptadores LoRA de terceros para usarlo con **OpenCode**, **Claude Code** y **pi**, pero los propios autores avisan de que no se han re-evaluado en GGUF. Trátalos como experimentales.


> [!tip]- Casos de uso: desarrollo
> 
> - **Escribir y explicar scripts** (Python, Bash, parsers de salida de herramientas, automatizaciones de tus notas).
> - **Refactorizar y revisar código** pequeño o mediano.
> - **Agente local en terminal:** conectar el modelo a `llama.cpp`/Ollama y usarlo desde **OpenCode** o **pi**, sin enviar tu código a servidores externos.
> - **Documentar:** resumir código, generar README o comentarios.
> - **Qwen3.6** suele ser la apuesta para código más exigente; **LFM2.5** para tareas rápidas y agentes ligeros. Verifícalo con tus propias pruebas.

> [!tip]- Casos de uso: ciberseguridad (estudio y defensa)
> 
> - **Tutor para HTB Academy:** explicar conceptos (SQLi, XSS, IDOR, SSRF), pedir pistas en lugar de la solución, resumir módulos.
> - **Convertir writeups** a tu formato de Obsidian y mantenerlos ordenados.
> - **Analizar salidas** de `nmap`, `ffuf` o `sqlmap` que pegues, y proponer qué revisar después (solo en entornos autorizados).
> - **Revisión de código para seguridad:** pedirle que señale patrones inseguros en tu propio código.
> - **Lectura de logs y alertas** para aprender triaje.
> - **Privacidad:** al ser local, tus notas, capturas y salidas de laboratorio **no salen de tu máquina**. Esa es la ventaja principal frente a un servicio en la nube.

> [!warning]- Límites y precauciones
> 
> - Un modelo local con 2B-3B parámetros activos **puede equivocarse**: inventar CVEs, comandos o flags inexistentes. **Verifica siempre** en la documentación oficial.
> - No lo uses como fuente única para decidir qué atacar. Pruébalo solo en laboratorios y objetivos con autorización.
> - **Descarga solo desde repos de confianza** (unsloth, LiquidAI, ggml-org). Hay muchas variantes de terceros con nombres parecidos (merges, "uncensored", LoRA); revisa quién las publica antes de bajar decenas de GB.
> - Los adaptadores LoRA para agentes **no están evaluados en GGUF**: pueden rendir distinto.
> - Si el modelo corre un agente con acceso a tu terminal, **revisa los comandos antes de aprobarlos**: una alucinación puede borrar o modificar archivos.

> [!danger]- No hagas esto
> 
> - No descargues el repo completo "a ciegas": los repos con todas las cuantizaciones pueden ocupar **más de 200 GB**. Descarga solo el archivo `.gguf` que necesites.
> - No dejes un servidor de modelo (`llama-server`, puerto 8080) expuesto a la red sin autenticación.
> - No pegues credenciales, tokens ni claves de API en las consultas.

> [!question]- Pendientes por confirmar
> 
> - ¿Cuánta RAM tiene mi MacBook Pro M5? (ejecutar el comando de arriba).
> - ¿Qué cuantización exacta voy a descargar y de qué repo?
> - Tamaño real de los archivos de LFM2.5 (pestaña "Files" del repo; los números de arriba son estimaciones).
> - ¿Qué versión de `llama.cpp` tengo y soporta MTP?
> - Probar ambos con las mismas 3 tareas (un script, una revisión de código, un resumen de writeup) y anotar velocidad y calidad.

## Fuentes

- unsloth/Qwen3.6-35B-A3B-MTP-GGUF: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- ggml-org/Qwen3.6-35B-A3B-MTP-GGUF (instrucciones MTP): https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-MTP-GGUF
- Tamaños de referencia de cuantizaciones (IQ4_XS 19 GB, Q8_0 37 GB): https://huggingface.co/buckets/Kyonbyte/Qwen3.6-35B-A3B-uncensored-heretic-GGUF-bucket
- Tamaños en una variante MTP (IQ4_XS 18.2 GB): https://huggingface.co/peculiar-ragdoll/Nail-Qwen3.6-35B-A3B-GGUF-MTP
- LiquidAI/LFM2.5-24B-A2B-GGUF: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Ficha del modelo LFM2.5-24B-A2B (razonamiento, 131K, MLX-4bit): https://huggingface.co/unsloth/LFM2.5-24B-A2B