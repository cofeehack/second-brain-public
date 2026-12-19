**MLX** es un ==marco de trabajo de código abierto (framework) creado por el equipo de investigación de inteligencia artificial de Apple==

https://machinelearning.apple.com/research/exploring-llms-mlx-m5
https://github.com/ml-explore/mlx-lm

### [¿Qué es MLX?](https://machinelearning.apple.com/research/exploring-llms-mlx-m5#what-is-mlx)

[MLX](https://mlx-framework.org/) es un framework de código abierto para matrices, eficiente, flexible y altamente optimizado para procesadores Apple Silicon. Puedes usar MLX en una amplia variedad de aplicaciones, desde simulaciones numéricas y computación científica hasta aprendizaje automático. MLX incluye soporte integrado para el entrenamiento e inferencia de redes neuronales, incluyendo la generación de texto e imágenes. MLX facilita la generación de texto y el ajuste de modelos de lenguaje complejos en dispositivos Apple Silicon.

MLX aprovecha la arquitectura de memoria unificada de Apple Silicon. Las operaciones en MLX pueden ejecutarse tanto en la CPU como en la GPU sin necesidad de transferir memoria. Su API sigue de cerca la de [NumPy](https://numpy.org/) , resultando familiar y flexible. MLX también incluye paquetes avanzados para redes neuronales y optimizadores, además de transformaciones de funciones para la diferenciación automática y la optimización de grafos.

Comenzar a usar MLX en Python es tan sencillo como:

```python
pip install mlx
```
### [Ejecutar másteres en derecho (LLM) en Apple Silicon.](https://machinelearning.apple.com/research/exploring-llms-mlx-m5#running--llms-on-apple-silicon)

MLX LM es un paquete basado en MLX para generar texto y ajustar modelos de lenguaje. Permite ejecutar la mayoría de los modelos de lenguaje de programación (LLM) disponibles en Hugging Face. Puedes instalar MLX LM con:

```python
pip install mlx-lm
```

****
### [Rendimiento de inferencia en M5 con MLX](https://machinelearning.apple.com/research/exploring-llms-mlx-m5#inference-performance-on-m5-with-mlx)

Los aceleradores neuronales de GPU introducidos con el chip M5 proporcionan operaciones de multiplicación de matrices dedicadas, fundamentales para muchas cargas de trabajo de aprendizaje automático. MLX aprovecha el marco de trabajo de Operaciones Tensoriales (TensorOps) y Primitivas de Rendimiento de Metal, introducido con Metal 4, para admitir las características de los aceleradores neuronales. Para ilustrar el rendimiento de M5 con MLX, realizamos pruebas de rendimiento con un conjunto de modelos lineales de aprendizaje (LLM) de diferentes tamaños y arquitecturas, ejecutándose en [un MacBook Pro con M5 y 24 GB de memoria unificada](https://www.apple.com/macbook-pro/specs/) , y los comparamos con un MacBook Pro M4 con una configuración similar.

Evaluamos Qwen 1.7B y 8B, en precisión nativa BF16, y modelos Qwen 8B y Qwen 14B cuantizados a 4 bits. Además, comparamos dos Mixture of Experts (MoE): Qwen 30B (3B parámetros activos, cuantizado a 4 bits) y GPT OSS 20B (en precisión nativa MXFP4). La evaluación se realiza con `mlx_lm.generate`y se informa en términos de tiempo para la primera generación de token (en segundos) y velocidad de generación (en términos de token/s). En todas estas comparaciones, el tamaño de la solicitud es 4096. La velocidad de generación se evaluó al generar 128 tokens adicionales.

El rendimiento del modelo se informa en términos de tiempo hasta el primer token (TTFT) para los MacBook Pro M4 y M5, junto con la aceleración correspondiente.
___

~~~

mlx_lm.chat --model mlx-community/Llama-3-8B-Instruct-4bit
~~~