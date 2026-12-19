
## Bash Scripting

Automatización de tareas mediante scripts en el intérprete de comandos Bash.

---

Los scripts Bash permiten automatizar tareas repetitivas y crear herramientas propias de pentesting combinando comandos del sistema con lógica de programación.

#### Estructura básica
~~~bash
#!/bin/bash
# Shebang: indica que se ejecute con Bash

  

# Variables
nombre="hack4u"
edad=25
echo "Hola $nombre, tienes $edad años"

  

# Argumentos posicionales
echo "Script: $0"
echo "Primer argumento: $1"
echo "Todos: $@"
echo "Cantidad: $#"
~~~

#### Condicionales

~~~bash
# if-else

if [ $edad -gt 18 ]; then
    echo "Mayor de edad"
elif [ $edad -eq 18 ]; then
    echo "Justo 18"
else
    echo "Menor"
fi
 

# Comparaciones de archivos

if [ -f /etc/passwd ]; then echo "Existe"; fi
if [ -d /tmp ]; then echo "Es directorio"; fi
if [ -w /tmp/test ]; then echo "Es escribible"; fi
~~~

#### Bucles

~~~
# For

for i in $(seq 1 10); do

    echo "Iteración $i"

done

  

# While

while read linea; do

    echo "$linea"

done < archivo.txt

~~~









#### Scripting en Bash Videos

https://youtube.com/playlist?list=PLlb2ZjHtNkpjgtjnZjXHQojIrXd4DxRNg

**Scripting en Bash para principiantes #1**
https://www.youtube.com/watch?v=RUorAzaDftg

**Bash #2**
https://youtu.be/\_OpD54Q9hZc

**Scripting avanzado**
https://youtu.be/Mwt\_RbdpJhk

**Scripting avanzado en phayton**
https://youtu.be/JMttX\_f5VZk

<https://learnxinyminutes.com/docs/bash/>

* * *

#### Bash scripting          //curso de Antonio Sarosi

Bash scripting parte 1: Hola Mundo
Bash scripting parte 2: Lógica en bash
Bash scripting parte 3: Bucles y parámetros
Bash scripting parte 4: Calculando cuánto ocupa un directorio
Bash Scripting parte 5: Automatiza tus tareas con bash
Bash scripting final: Añade prefijos a tus archivos de música




