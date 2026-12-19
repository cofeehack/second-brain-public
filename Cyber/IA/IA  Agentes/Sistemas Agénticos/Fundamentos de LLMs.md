# Fundamentos de LLMs

## ¿Qué es un LLM?
Modelo de lenguaje entrenado con millones de textos para predecir la siguiente palabra. Ej: Llama, GPT, Qwen, Mistral.

## Conceptos clave
- **Token**: Unidad mínima (palabra o subpalabra). 1 token ≈ 0.75 palabras en inglés.
- **Context Window**: Memoria máxima del modelo (ej: 8k, 32k, 128k tokens).
- **Temperatura**: Controla creatividad (0 = determinista, 1 = creativo).
- **System Prompt**: Instrucción fija que define el rol del modelo.

## Tipos de modelos
| Tipo | Ejemplo | Uso |
|------|---------|-----|
| Base | Llama-3.2-3B | Razonamiento puro |
| Instruct | qwen2.5-coder:7b | Sigue instrucciones |
| Fine-tuned | Versiones especializadas | Dominio específico (seguridad, código) |

## Prompting para agentes
```
System: Eres un agente de ciberseguridad. Tu tarea es...
User: Escanea el puerto 80 de 10.10.10.1
```
- **Few-shot**: Dar ejemplos en el prompt.
- **Chain-of-Thought**: Pedir razonamiento paso a paso.
- **Structured Output**: Forzar JSON/YAML en la respuesta.

## Provedores locales (útiles para pentesting)
- **Ollama** — Ligero, corre en CPU/GPU, ideal para air-gapped.
- **llama.cpp** — Optimizado para CPU, cuantizaciones (GGUF).
- **vLLM** — Para servidores, alto throughput.

> [[Arquitectura de Agentes]] → Cómo usar LLMs dentro de un loop agéntico.
