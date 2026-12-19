
https://www.kali.org/blog/kali-llm-claude-desktop/


cambiar el esfuerzo

![[Pasted image 20261216155410.png|818]]

/effort 

*/plan*
El "modo plan" es un modo de trabajo del asistente en el que solo investiga y propone un plan. No modifica archivos ni ejecuta cambios hasta que tú lo apruebas. Sirve para revisar primero qué se va a hacer y decidir antes de aplicar nada.

*/status*
![[Pasted image 20261216155953.png|1024]]


![[Pasted image 20261216160159.png|745]]

*/cont*
![[Pasted image 20261216170745.png]]
### Cuándo usarlo

- Cuando la conversación ya es larga y quieres saber si estás cerca del límite.
- Si notas que Claude empieza a responder peor, porque el contexto lleno puede degradar las respuestas.
- Para ver qué está ocupando más espacio (por ejemplo, servidores MCP o archivos de memoria).
![[Pasted image 20261216170945.png|769]]


###  /permissions

 **qué puede hacer Claude por sí solo y qué necesita que tú apruebes antes**: leer archivos, editar, ejecutar comandos de terminal, etc.
- **Allow (permitir):** herramientas o comandos que Claude puede usar **sin preguntarte**. El texto de tu captura lo dice: "Claude Code won't ask before using allowed tools".
- **Ask (preguntar):** las que siempre te piden confirmación antes de ejecutarse.
- **Deny (denegar):** las que Claude **no puede usar nunca**, aunque se lo pidas.
- **Recently denied:** acciones que se rechazaron hace poco, por si quieres revisarlas o cambiar de opinión.
- **Workspace:** las carpetas a las que Claude tiene acceso, además de la carpeta donde lo abriste.

La opción **"Add a new rule…"** te deja crear una regla nueva, por ejemplo permitir siempre un comando concreto como `git status`.

![[Pasted image 20261216191431.png]]


![[Pasted image 20261216191403.png|512]]

[https://code.claude.com/docs/en/tools-reference](https://code.claude.com/docs/en/tools-reference)
___
*listar todos los archivos*
![[Pasted image 20261216212016.png|637]]


### Checkpoints

Es el comando **`/rewind`** de Claude Code, una especie de "deshacer". Cada mensaje que envías crea un punto de control, y puedes volver a cualquiera de ellos. [code.claude.com](https://code.claude.com/docs/en/checkpointing)

Se abre escribiendo `/rewind`, o presionando `Esc` dos veces con el cuadro de texto vacío. Eliges el mensaje al que quieres volver y luego la acción: [code.claude.com](https://code.claude.com/docs/ja/checkpointing)

- **Restaurar código y conversación:** ambos vuelven a ese punto.
- **Restaurar solo la conversación:** el código se queda como está.
- **Restaurar solo el código:** se revierten los archivos y se conserva el chat.
- **Resumir:** condensa parte de la conversación para liberar contexto.

Ten cuidado antes de restaurar, porque puede cambiar tus archivos:

- No rastrea los cambios hechos con comandos de terminal (`rm`, `mv`, `cp`), así que normalmente no los puede deshacer. [code.claude.com](https://code.claude.com/docs/en/checkpointing)
- No reemplaza a Git. Haz un commit antes de tareas grandes.

### 14 - Sesiones

