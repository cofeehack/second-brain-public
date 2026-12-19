### ¿Qué es el Agente Clasificador?

El Agente Clasificador AI es un nodo especializado en n8n que utiliza inteligencia artificial para categorizar automáticamente información según criterios predefinidos. Funciona como un «organizador inteligente» que analiza datos de entrada y los distribuye en categorías específicas.

### Función principal

Su trabajo es examinar texto, mensajes o datos y determinar a qué categoría o clase pertenecen, permitiendo automatizar la toma de decisiones en tus workflows basándose en el contenido analizado.

### Componentes clave

**Entrada de datos**

- Recibe texto, emails, tickets, mensajes de chat, formularios
- Procesa el contenido para entender su contexto y significado

**Categorías definidas**

- Configuras las clases o categorías posibles
- Describes cada categoría con ejemplos o criterios claros
- El agente aprende a distinguir entre ellas

**Salida estructurada**

- Asigna una categoría a cada entrada
- Puede incluir nivel de confianza en la clasificación
- Permite enrutar el flujo según la categoría detectada

### Casos de uso prácticos

**Soporte al cliente**

- Clasificar tickets: Técnico, Facturación, Ventas, Quejas
- Priorizar por urgencia: Alta, Media, Baja
- Detectar idioma del mensaje

**Gestión de emails**

- Organizar correos: Personal, Trabajo, Spam, Importante
- Identificar intención: Solicitud, Consulta, Reclamo

**Análisis de feedback**

- Sentimiento: Positivo, Negativo, Neutro
- Tema: Producto, Servicio, Precio, Envío

### Configuración en n8n

**Paso 1: Añadir el nodo**

- Buscar «AI Agent» o «Classifier» en n8n
- Conectarlo después de tu fuente de datos

**Paso 2: Definir categorías**

Categoría 1: "Soporte Técnico"
Descripción: "Problemas con el producto, errores, mal funcionamiento"

Categoría 2: "Ventas"
Descripción: "Preguntas sobre precios, disponibilidad, características"

Categoría 3: "Facturación"
Descripción: "Pagos, facturas, reembolsos, cobros"

**Paso 3: Configurar el modelo**

- Seleccionar el modelo de IA (GPT-4, Claude, etc.)
- Ajustar el prompt del sistema si es necesario
- Definir el formato de salida esperado

### Mejores prácticas

**Definiciones claras**

- Describe cada categoría sin ambigüedades
- Proporciona ejemplos representativos
- Evita solapamientos entre categorías

**Validación**

- Prueba con datos reales antes de producción
- Ajusta las descripciones según resultados
- Considera añadir una categoría «Otros» o «No clasificado»

**Optimización**

- Usa modelos más económicos si la tarea es simple
- Implementa caché para clasificaciones repetidas
- Monitorea la precisión regularmente

### Ventajas clave

- **Automatización inteligente**: Sin reglas rígidas if/then
- **Adaptabilidad**: Entiende contexto y matices del lenguaje
- **Escalabilidad**: Procesa grandes volúmenes sin intervención
- **Precisión creciente**: Mejora con ajustes y refinamiento

El Agente Clasificador AI transforma datos no estructurados en decisiones automatizadas, siendo fundamental para workflows inteligentes que necesitan entender y organizar información de forma autónoma.

__________
## ¿Qué es un sistema multiagente?

Un sistema multiagente es una arquitectura donde varios agentes de IA trabajan juntos de forma coordinada para resolver tareas complejas. Cada agente tiene una especialización específica y colaboran entre sí para lograr mejores resultados.

### Estructura en n8n

En n8n, puedes construir un sistema con:

**Agente Principal (Supervisor)**

- Actúa como coordinador central
- Recibe la consulta inicial del usuario
- Analiza qué tipo de ayuda se necesita
- Decide qué subagente es más apropiado para la tarea
- Recopila y presenta la respuesta final

**Subagentes Especializados**

- Cada uno experto en un área específica
- Ejecutan tareas concretas cuando el agente principal los invoca
- Devuelven sus resultados al supervisor

### Ventajas de este enfoque

- **Mayor precisión**: Cada agente se enfoca en lo que mejor sabe hacer
- **Escalabilidad**: Puedes añadir nuevos subagentes sin modificar todo el sistema
- **Mantenimiento sencillo**: Los cambios en un agente no afectan a los demás
- **Respuestas más completas**: Combinan conocimientos especializados

Plantilla de prompt: [Descargar](https://society.eskailet.com/wp-content/uploads/2025/08/Plantilla-de-Prompt-para-Agente-IA-en-n8n.pdf)


## Filtros de Protección para Bots de Telegram en n8n

### ¿Por qué necesitas filtros de seguridad?

Los bots de Telegram son públicos y cualquiera puede interactuar con ellos. Sin protección adecuada, tu bot puede ser víctima de spam, abuso, consumo excesivo de recursos o acceso no autorizado. Los filtros actúan como «guardias de seguridad» que verifican cada mensaje antes de procesarlo.

**Filtro de usuarios autorizados**

- Lista blanca de IDs de usuario o username permitidos
- Bloquea automáticamente mensajes de desconocidos
- Ideal para bots privados o de empresa

### Implementación en n8n

#### Configuración básica del filtro

**Paso 1: Después del nodo Telegram Trigger**

~~~JS
[Telegram Trigger] → [IF Node (Filtro)] → [Procesar mensaje]
                            ↓
                     [Mensaje rechazado]
~~~
**Paso 2: Configurar el nodo IF**

**Filtro por ID de usuario:**
~~~JS
{{ $json.message.from.id }}
// Operador: "es igual a" o "está en lista"
// Valor: 123456789 (tu ID de Telegram)
~~~
**Filtro por username:**

~~~JS
// Lista de usuarios permitidos
{{ ['usuario1', 'usuario2', 'usuario3'].includes($json.message.from.username) }}
~~~
´Con estos filtros, tu bot de Telegram estará protegido contra uso indebido mientras mantienes una experiencia fluida para usuarios legítimos.´