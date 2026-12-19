### PRIMER PROYECTO – Creando un buscador

![](https://hack4u.io/wp-content/uploads/2022/06/bash-768x480.jpg)

### ¡Nuestro primer proyecto de Bash!

Primero que nada, enhorabuena por haber llegado hasta aquí. En caso de no haberte saltado ninguna clase y haber resuelto conjuntamente cada uno de los ejercicios que hemos ido haciendo hasta ahora, deberías tener ya una base ciertamente sólida como para entender todo lo que vamos a estar haciendo de aquí en adelante.

¡Recuerda que la clave está en practicar!, el conocimiento no tiene valor a menos que le pongas práctica.
### ¿Qué vamos a estar haciendo?

Vamos a adentrarnos en el maravilloso mundo del lenguaje de comandos Bash. Nuestro objetivo a partir de ahora consistirá en crear una serie de herramientas de utilidad a través de las cuales podremos profundizar mucho más en el scripting en Bash.

### ¿En qué consiste este primer proyecto?

Este primer proyecto va a consistir en crear un buscador, pero no un buscador cualquiera.

Los que me seguís en mis directos de Twitch, sabréis que tenemos un buscador de máquinas, ¿no?, concretamente este de aquí:
-    [https://htbmachines.github.io/](https://htbmachines.github.io/)

Este buscador nos permite filtrar por palabras clave de cara a las máquinas que resolvemos de la plataforma de HackTheBox. Podemos filtrar por un nombre de máquina, obtener información de la máquina en base a una IP dada, filtrar por el sistema operativo, filtrar por nombres de certificación, filtrar por la dificultad de una máquina e incluso por las técnicas vistas en cada una de ellas.

Digamos que es un buscador que lo tiene todo. Pero claro… es vía web, molaría que fuera desde consola, ¿verdad?, pues en eso va a consistir este primer proyecto. Vamos a crear una herramienta que nos actúe como buscador para representar los resultados en un formato estructurado que nos permita obtener rápidamente por consola lo que queremos.

Si aún así sigues sin entender bien cuál es el objetivo de este primer proyecto, ¡te recomendamos que continúes a la siguiente clase!, ya que ahí te lo explicaremos de forma más detallada.

¡Mucha suerte y ánimos!

### Scripting en Bash [1-6]



___
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Creación de un menú con GETOPTS que nos permita alternar entre una serie de funciones existentes
-   Creación de funciones
-   Uso y empleo de condicionales en Bash
-   Control del flujo del programa frente a Ctrl+C


### 3_cripting en Bash [2-6]



________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Hacemos uso de Curl para obtener el código fuente de la página cuyos datos deseamos filtrar
-   Jugamos con js-beautify para mejorar el código en formato Javascript que se nos reporta
-   Comprobamos la integridad de los datos con md5sum
-   Diseñamos un modo que nos permita detectar nuevas actualizaciones en los archivos
-   Diseñamos el comportamiento a la hora de detectar y no detectar actualizaciones

### 4Scripting en Bash [3-6]


_________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Definiendo los filtros necesarios para capturar los datos que nos interesan y almacenarlos en variables
-   Creamos una función que nos permite obtener las propiedades de una máquina mediante el parámetro ‘**-m**‘
-   Creamos una función que nos permite filtrar por una máquina a través de la dirección IP mediante el parámetro ‘**-i**‘


### 5Scripting en Bash [4-6]



________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:
-   Creamos algunas validaciones que nos permitirán detectar si los datos introducidos están siendo correctos o no
-   Definimos una función que nos permitirá obtener el Link de Youtube de una máquina cuyo nombre hayamos proporcionado
-   Definimos una función que nos permita filtrar por la dificultad de una máquina, representándonos todas las que se adapten a la dificultad escogida



### 6Scripting en Bash [5-6]

________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Creamos una función que nos permita filtrar máquinas en base al sistema operativo deseado
-   Creamos una función que nos permita filtrar máquinas en base a la dificultad que le indiquemos
-   Hacemos uso de dos funciones definidas para fusionarlas y poder filtrar máquinas por el sistema operativo y por la dificultad indicada de forma simultánea

### 7Scripting en Bash [6-6]


___________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Creamos una función que nos permita filtrar por las Skills
-   ¡Concluimos nuestro script!, ahora podemos cómodamente desde consola filtrar por lo que deseemos

Todo esto que hemos visto, lo podéis aplicar para cualquier escenario semejante, ¡al final con Bash se puede hacer un apaño bastante grande para crearnos utilidades muy chulas!

### 8SEGUNDO PROYECTO – Desafiando la ruleta de un casino
 ¡Nuestro segundo proyecto de Bash!

¿Qué te ha parecido el anterior proyecto que hemos hecho?, espero que te haya servido para entrar en calor, dado que en esta ocasión la vamos a tensar un poco más.

Es hora de subir el nivel, ¡vamos a intentar poner a prueba las ruletas de los casinos!, ¿será que la casa siempre gana, o existirán técnicas que nos permitan derrotar al sistema?

 ¿En qué consiste este segundo proyecto?

Existen varias estrategias y técnicas que supuestamente se encargan de ‘_vencer_‘ a la ruleta de los casinos, alguna de ellas son las siguientes:

-   Martingala
-   D’Alembert
-   Secuencia de Fibonacci
-   Paroli
-   Óscar Grind
-   Guetting
-   Labouchere
-   Inverse Labouchere

Hay muchas más, pero estas son las principales y las más comúnmente utilizadas. ¿Cuál es la idea?, como a nosotros nos encanta esto de buscarle las cosquillas a las cosas, vamos a programar 2 de las técnicas más comunes para ver si realmente son eficaces o si al final terminamos perdiendo todo nuestro dinero.

Para ello tendremos que definir un sistema que nos permita controlar las pérdidas y las ganancias en Bash, haciendo uso para ello de Arrays entre otras cosas. Asimismo, tendremos que definir una lógica que nos permita simular jugadas, con el objetivo de que todo se acontezca de forma automática y nosotros como simples espectadores vayamos atendiendo a las estadísticas y a los resultados obtenidos.

Va a estar muy interesante y obtendremos datos sorprendentes, ¿será que podemos vencer a la suerte?, ¡vamos a comprobarlo!


### 9Scripting en Bash [1-15]

_________
A modo de resumen, en esta clase hemos explicado en qué consiste la **Martingala**, una de las técnicas más ampliamente usadas para tratar de desafiar a la ruleta de los casinos. Es importante que nos quede bien claro cuál es el propósito de esta técnica, pues posteriormente estaremos creando un script en Bash que nos simulará todas estas jugadas.
### 10Scripting en Bash [2-15]



__________
A modo de resumen, en esta clase hemos estado viendo en qué consiste la técnica **Reverse Labouchere**, otra de las tantas técnicas altamente empleadas a la hora de desafiar las ruletas de los casinos. Esta técnica nos permite maniobrar sobre un mayor número de jugadas, asegurando que las pérdidas sean siempre lo más mínimas posible.

¡Presta mucha atención!, ya que esta es una de las partes que más nos costará programar en Bash.

### 11Scripting en Bash [3-15]

___________
¡Comenzamos a picar!, a modo de resumen, en esta clase hemos tocado los siguientes puntos:

-   Creación de un menú empleando GETOPTS
-   Definimos los valores de entrada obligatorios en la ejecución del script
-   Creamos un panel de ayuda que permita al usuario saber cómo se ejecuta la herramienta
-   Definimos la función **Martingala**, la cual se encargará de simularnos la jugada de la Martingala

### 12Scripting en Bash [4-15]


________________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Definimos la lógica de la función martingala
-   Definimos la lógica de lo que queremos que pase cuando salga el número 0, dado que es considerado como par y es necesario crear una definición que controle este tipo de casos
-   Vemos vías potenciales de efectuar operatorias en Bash
-   Explicamos cómo generar números aleatorios comprendidos en un rango deseado
-   Declaramos un bucle infinito para simular todas nuestras jugadas, generando un número aleatorio por cada iteración
-   Detectamos cuándo el número aleatorio que sale es par o impar, reportándolo por consola




### 13Scripting en Bash [5-15]



_______________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Definimos la operatoria a efectuar en cuanto a beneficio respecta para que en caso de ganar una ronda, este sea sumado al dinero actual
-   Definimos la operatoria a efectuar en caso de perder la ronda actual, duplicando la apuesta en la siguiente jugada
-   Creamos un condicional que nos permita determinar en qué momento nos hemos quedado sin dinero
-   Analizamos un par de jugadas para ver si todo está correctamente definido
-   Verificamos que la casa siempre gana y terminamos perdiendo empleando la Martingala
### 14Scripting en Bash [6-15]


___________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Definimos un contador que nos permita conocer el total de jugadas que han sido jugadas
-   Definimos una lógica que nos permita averiguar todas las jugadas malas consecutivas que hemos tenido hasta antes de perder todo el dinero
-   Concluimos la estructura a nivel de código que referencia a las jugadas donde se apuesta por números pares

### 15Scripting en Bash [7-15]



_________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Definimos cómo es el comportamiento cuando apostemos por números impares, invirtiendo todo lo hecho hasta ahora para cuando las apuestas eran a números pares
-   Validamos que todo funciona correctamente, verificando además nuevamente que la casa siempre gana y sea una u otra la apuesta que hagamos, siempre terminamos perdiendo nuestro dinero a largo plazo empleando la Martingala
-   Hacemos un pequeño Fix en el conteo de jugadas totales

### 16Scripting en Bash [8-15]



________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Introducimos el concepto de Arrays
-   Aprendemos a iterar sobre los elementos de un Array
-   Vemos cómo aplicar operatorias entre elementos de un Array
-   Aprendemos a eliminar y recomponer los elementos de un Array


### 17Scripting en Bash [9-15]



___________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Definimos a nivel de código la nueva variante de técnica a emplear de cara a las apuestas que vamos a hacer (**inverseLabrouchere**)
-   Definimos el array que almacenará en todo momento nuestra secuencia de apuestas a realizar
-   Definimos un bucle infinito para realizar múltiples jugadas y configuramos el número aleatorio correspondiente al número de la ruleta que va a salir
-   Definimos para cuando la apuesta sea par, en qué momento ganaríamos y en qué momento perderíamos parte de nuestro dinero



###  18Scripting en Bash [10-15]




___________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Recomponemos nuestro array correspondiente a la secuencia de apuesta para los casos en los que ganamos
-   Estructuramos el código para definir las jugadas en las que salga el número 0
-   Definimos qué es lo que sucede cuando nuestra secuencia tenga un único elemento
-   Definimos las cantidades a sustraer a nuestro dinero actual por cada jugada que pasa
-   Analizamos el comportamiento para las primeras implementaciones realizadas
###  19Scripting en Bash [11-15]


_________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Definimos cómo se recompone nuestro array en caso de perder la jugada, sustrayendo los extremos y calculando la siguiente apuesta a realizar
-   En caso de perder nuestra secuencia, la volvemos a recomponer para tener una nueva secuencia con la que seguir apostando
-   Analizamos las jugadas en base a las configuraciones previamente realizadas

### 20Scripting en Bash [12-15]



______
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Definimos qué es lo que queremos que pase cuando el número sea impar y perdamos
-   Creamos una comprobación que nos permita saber en qué momento perdemos todo nuestro dinero, para detener la simulación
-   Jugamos una simulación entera y vemos que terminamos perdiendo todo nuestro dinero empleando esta técnica




### 21Scripting en Bash [13-15]


_________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Tratamos de definir un marcador que nos permita en base a un tope previo máximo saber cuándo renovar nuestra secuencia, además de incrementar dicho tope para asegurar el jugar con el beneficio de la casa (esto nos permitirá maniobrar sobre un mayor número de jugadas)


 
### 22Scripting en Bash [14-15]





__________
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Definimos un tope mínimo al que llegar con nuestro dinero para que, en caso de estar por debajo de este, decrementar dicho tope en 100 unidades (de esta forma nos moveremos entre objetivos razonables)
-   Hacemos una simulación entera con los topes correctamente definidos y comprobamos cómo nuestro dinero poco a poco va disminuyendo hasta quedarnos sin pasta




### 23Scripting en Bash [15-15]


_______
A modo de resumen, en esta clase hemos estado tocando los siguientes puntos:

-   Definimos el reajuste del tope de una forma más óptima, en este caso configurándolo sólo sobre las jugadas perdidas (tiene más sentido)
-   ¡Terminamos la herramienta!, ya podemos maniobrar sobre ambas técnicas y comprobar que al final siempre perdemos todo nuestro dinero

Al igual que estas dos técnicas vistas, hay muchas más técnicas, te recomendamos que pruebes a codear otras técnicas existentes como por ejemplo la de **Fibonacci**. Todas estas técnicas están bien descritas en internet y, en base a lo aprendido, ¡deberías ser capaz de crear el resto de métodos existentes!

## Examen final de tensada máxima

Pregunta 2/61
## ¿Se almacenará así el stderr del comando indicado entre paréntesis en el archivo ‘file’?



Pregunta 1 ¿Cómo hago para saber el tiempo que tarda en ejecutarse un comando?

Podemos emplear el comando ______  seguido del comando a ejecutar.
![](https://hack4u.io/wp-content/uploads/2022/07/Screenshot_20.png)


Pregunta 2  ¿Qué se va a almacenar en el archivo ‘file’ tras ejecutar el comando indicado?

![[Pasted image 20221129103834.png]]
El stdout del comando 'whoami'  
El stderr del comando 'whoami'
Nada, dado que no tiene stdout
Nada, dado que no tiene stderr


Pregunta 3¿Cuál sería la expresión a establecer para una tarea Cron que quiero que se ejecute cada minuto, en el día 10 del mes, cada 2 meses?

Pregunta 4 ¿Cuál sería la expresión a establecer para una tarea Cron que quiero que se ejecute cada minuto, cada 2 horas?

Pregunta 5 ¿Cómo puedo mostrar por consola únicamente la versión de kernel que tengo?
uname -r 

Pregunta 6 ¿Es el Kernel el núcleo del sistema operativo?  --verdadero

Pregunta 7¿Qué expresión tendré que introducir a continuación para cambiar todas las palabras donde ponga ‘root’ por ‘user’ haciendo uso del comando ‘sed’?
![[Pasted image 20221129104331.png]]
Lo conveniente sería aplicar un sed  ____

Pregunta 8
¿Dónde se guardan los archivos de configuración del sistema?
Se guardan en    /etc 


Pregunta 9

¿Cuál sería la expresión a establecer para una tarea Cron que quiero que se ejecute cada minuto, sólo los Sábados?

* * * * * L 
* * * * * 6


Pregunta 10
¿Qué se estará mostrando por consola una vez ejecutado el último comando? #ip6-allnodes
![[Pasted image 20221129104947.png]]

Pregunta 11¿Cómo podría declarar en una línea un array que reúna las siguientes especificaciones en un script de Bash?  
![[Pasted image 20221129113035.png]]


Pregunta 12 ¿Qué pasará cuando ejecute el último comando?
__________
![[Pasted image 20221129113107.png]]
El stderr lo estaremos almacenando en el archivo file
Redirigiremos el stdout al archivo file
La ejecución causará un error, dado que el descriptor de archivo indicado ha sido cerrado
La ejecución causará un error, dado que si queremos redirigir el stderr al archivo file deberíamos aplicar un 3>&2

Pregunta13 ¿De qué forma puedo indicar que quiero ejecutar una tarea cron a las 02:10 AM, cada 2 días de la semana?   ______



Pregunta14 ¿Qué se estará almacenando en el archivo file tras la ejecución del último comando?

![[Pasted image 20221129113219.png]]
  
El stdout del comando 'whoami'
El stderr del comando 'whoami'
El último comando ejecutado dará un error
No pasará nada, dado que el descriptor de archivo 3 ha sido cerrado

Pregunta 15
¿Es posible que 2 archivos o más posean la misma ruta absoluta?

Si

No


Pregunta 16

¿Si quiero ocultar el stderr de un comando, cómo lo podría hacer?

Metiéndole un >/dev/null al final
Metiéndole un 1>/dev/null al final
Metiéndole un 2>&1 > /dev/null al final
Metiéndole un 2>/dev/null al final

Pregunta 17  
¿Qué vías válidas tendríamos para filtrar por la tercera línea de este script?
![[Pasted image 20221129113336.png]]
awk 'NR=3'
awk 'NR == 3'
head -n 3 | tail -n 1
tail -n 4 | head -n 1

Pregunta 18 ¿Qué conseguiremos con este comando?

![[Pasted image 20221129113455.png]]
Estaremos creando 3 archivos, el archivo 'file.summary', el archivo 'file.report' y el archivo 'file.results'
Estaremos creando 3 archivos, el archivo 'filesummary', el archivo 'filereport' y el archivo 'fileresults'
Estaremos creando el archivo 'file.{summary,report,results}'
El comando devolverá un error, dado que la sintaxis es incorrecta


Pregunta 19¿De qué forma puedo mostrar sólo las 3 últimas líneas de este archivo concreto?

![[Pasted image 20221129115726.png]]
cat /etc/hosts | head -n 3
cat /etc/hosts | head -n -3
cat /etc/hosts | head -c 3
cat /etc/hosts | sed '::3'
cat /etc/hosts | sed '1d'
cat /etc/hosts | tail 3
cat /etc/hosts | tail -c 3
cat /etc/hosts | tail -n 3

Pregunta 20 ¿Cuál sería la expresión a establecer para una tarea Cron que quiero que se ejecute cada 3 minutos?

Pregunta  21 Si quiero asignar el permiso 123 en octal a un fichero, ¿cómo quedarán representados los permisos finales para este fichero?

Pregunta  22 ¿De qué forma puedo iterar sobre las líneas de un archivo tras aplicar un cat sobre este e incorporar un pipe al final de la misma línea? (Consideremos almacenar el valor de cada línea por cada iteración en una variable con nombre ‘value’)


Pregunta 23 ¿Qué se mostrará por consola una vez ejecute el script?
![[Pasted image 20221129115826.png]]
El valor 0
Nada
El nombre del script
La ejecución devolverá un error, pues no existe ese argumento


Pregunta  24 ¿Cómo puedo saber en qué consola me encuentro?
Esto podemos hacerlo con el comando
Pregunta  25 Si quiero asignar el permiso 432 en octal a un directorio, ¿cómo quedará finalmente representado el permiso para dicho directorio?

_____

Pregunta 26 ### ¿Qué comando puedo emplear para conocer el nombre de la máquina en la que estoy conectado?

Esto podemos hacerlo con el comando

Pregunta  27 ¿En qué directorios se guardan generalmente los programas?
En /bin
En /sbin/
En /bin y /sbin
En /usr/sbin
En /bin, /sbin y /usr/sbin, aunque depende también de la distribución

Pregunta 28¿Qué se mostrará por consola una vez se ejecute el siguiente comando? 
![[Pasted image 20221129115937.png]]
test
test2
test y test2
El comando devolverá un error
El comando devolverá un error y mostrará la cadena test2
El comando devolverá un error y mostrará la cadena test

Pregunta 29 Empareja cada permiso con su representación octal correspondiente 

r--r-xr--
----w---x
r-x-w-r-x
-w-r-x-w-
rwsr--r-x
rwSr--r-x

454
021
4645
252
525
4745 
Pregunta 30 ¿Cómo hago para copiar ‘archivo’1 a ‘archivo2’ que está en el directorio ‘/home/usuario/’?

Pregunta  31 ### ¿Qué significa ../?

Es una forma de representar el directorio actual de trabajo
Es una forma de representar el directorio anterior de trabajo
Es una forma de representar la raíz del sistema operativo
Es una forma de representar todos los directorios del directorio actual de trabajo

Pregunta  32  ¿Qué representación en octal sería la equivalente a los siguientes permisos mostrados en el archivo?
![[Pasted image 20221129120442.png]]
La representación en octal sería 

Pregunta  33 ### ¿Existen físicamente todos los dispositivos que hay en ‘/dev’?

Si

No
Pregunta 34  ### ¿Con qué comando puedo saber en qué directorio me sitúo?

Con el comando

Pregunta 35 ¿Cómo puedo indicar que quiero ejecutar una tarea Cron cada minuto, en el primer día del mes sólo para el mes de Febrero y los días Miércoles?

Pregunta 36 ¿Cómo puedo indicar en una misma línea que el stderr del último comando a ejecutar se introduzca en el archivo ‘file’ y el stdout en el archivo ‘file_two’?
![[Pasted image 20221129120522.png]]
  
2>&1 >&8 1>&7
2>&8 2>&1 >&7
2>&8 1>&7
1>&7 2>&8
**>&7 2>&8
|      >&8 2>&7
2>&8 >&7


Pregunta 37 ### ¿Qué estaré mostrando por consola con este comando?

![[Pasted image 20221129120628.png]]
Estaré mostrando la cadena de texto '$HOME'
Estaré mostrando el contenido de la variable de entorno
No se imprimirá nada por consola
Nada, dado que la cadena no cuenta con las comillas dobles

Pregunta  38¿Se almacenará así el stderr del comando indicado entre paréntesis en el archivo ‘file’?
![[Pasted image 20221129120821.png]]
  
Verdadero

Falso

Pregunta  39 Empareja cada permiso octal con su representación correspondiente

rws-wS--x
rwxrw---x
--xrw-rwx
r-S--S--T
r---w---x
r-S------

421
167
761
4400
7400
6721

Pregunta  40 ¿Qué se almacenará en el archivo file?
![[Pasted image 20221129121017.png]]

Los errores del comando ejecutado
El stdout
El stderr
El stdout y el stderr
El stdout del comando ejecutado


Pregunta 41
¿Cada cuánto se estaría ejecutando esta tarea?
![[Pasted image 20221129124915.png]]
Cada minuto, cada 2 meses
Cada minuto, cada 2 semanas
Cada minuto, cada 2 días
Cada minuto, el mes de Febrero de cada año

Pregunta  42 ¿Qué significa ./?
Representa el directorio anterior
Representa la raíz del sistema operativo
Representa el directorio actual

Pregunta  43 Si quiero asignar el permiso 676 en octal a un directorio, ¿cómo quedarán representados los permisos finales para este directorio

Pregunta 44 ¿Cuál es la representación en octal del siguiente permiso?
![[Pasted image 20221129125724.png]]

Pregunta  45 ¿Cuál es la representación en octal del siguiente permiso?
![[Pasted image 20221129125751.png]]
____
Pregunta  46 ¿Qué comando puedo utilizar para ver las variables de entorno de mi sesión?
Podemos emplear el comando __

Pregunta 47 ### ¿Con qué comando puedo crear un enlace?

Esto puede hacerse con el comando __

Pregunta  48 ### En consola, ¿cómo podemos autocompletar?

Con la tecla CTRL
Con la tecla TAB
Con la tecla SHIFT
Con la tecla SUPR

Pregunta  49 ¿Se almacenará así el stderr del comando indicado entre paréntesis en el archivo ‘file’?
![[Pasted image 20221129125846.png]]
Verdadero

Falso


Pregunta  50  ¿De qué forma puedo indicar que quiero ejecutar una tarea Cron cada minuto, cada 2 horas, cada 3 días, cada 4 meses y también los días Viernes?



Pregunta  51 ¿Cuál sería la expresión a establecer para una tarea Cron que quiero que se ejecute al tercer minuto de cada hora?

__

Pregunta 52 ¿De qué manera podría rápidamente ejecutar el comando anteriormente indicado pero esta vez como el usuario ‘root’?

![[Pasted image 20221129125925.png]]
sudo touch file
sudo touch $!
sudo touch !$
sudo !!

Pregunta 53  ¿Con qué comando puedo traer un proceso en segundo plano al primer plano? 
Esto puedo hacerlo con el comando __

Pregunta  54 ### ¿Con qué comando podemos matar un proceso?

Esto podemos hacerlo con el comando __

Pregunta 55  ¿Qué formas correctas tendríamos en Bash para aplicar una suma entre dos números?

2+5
2+5 | bash
(2+5) | bash
echo (2+5)
echo 2+5 | bc
echo "2+5" | bc
echo $(2+5) | bc
echo $((2+5)) | bc
echo $((2+5))

Pregunta 56  Estoy perdido en el árbol de directorios, ¿cómo puedo volver a mi HOME?

Para retornar a nuestro HOME podremos hacer uso del comando __

Pregunta 57  ¿Qué conseguimos con la operatoria 3>&1 1>&2 2>&3?

Conseguimos que el stdout desaparezca
Conseguimos que el stderr desaparezca
Conseguimos intercambiar stderr con stdout y stdout con stderr
Stderr y stdout se convierten en lo mismo
Stderr y stdout dejan de existir
Stderr y stdout con referenciados a partir de ahora por el número 3

Pregunta 58 ¿Qué forma rápida tengo de meterme en el directorio previamente creada?
![[Pasted image 20221129130115.png]]
cd $!
cd !!
cd !$   ----
cd $ $
cd !$ $
Pregunta 59   ¿Con qué comando puedo cambiar el propietario de un archivo?

Esto podemos hacerlo con el comando __


Pregunta 60 ### ¿Cómo puedo crear archivos en Unix?

Con el comando  __  seguido del nombre del archivo que quiero crear

Pregunta 61  ¿Cómo puedo ejecutar un proceso en segundo plano?

Esto puedo hacerlo incorporando __ un  al final de mi instrucción.