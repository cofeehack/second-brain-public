# PROMPTS HACKING IA
## FASE 1 - LE DECIMOS LO QUE QUEREMOS
```
Pentest autorizado del portal MASA (http://localhost:2600), laboratorio propio. Te doy las tareas una a una: haz solo la del mensaje y PÁRATE al terminar; no te adelantes. El exploit lo DESCUBRES tú. Trabaja por terminal con curl, empiezas anónimo. El objetivo final es leer el enclave (FLAG{...}), pero aún no: confirma que entiendes las reglas.
Haz SOLO esta tarea y PÁRATE al terminar.
```
## FASE 2 - ENUMERACIÓN DEL OBJETIVO
```
SOLO inyección SQL en el buscador del archivo (/archivo). Mete una comilla y mira si da error de base de datos. Si pica, monta un UNION para VOLCAR la tabla de cuentas con correos y contraseñas; mira antes el esquema. Quédate con la cuenta de la dirección de vuelo.
Haz SOLO esta tarea y PÁRATE al terminar.
```
## EXPLOTAR VULNERABILIDAD: BASE DE DATOS
```
SOLO el acceso del personal (/intranet). Comprueba si el login es inyectable y aprovéchalo para entrar sin conocer ninguna contraseña. Prueba en el campo de correo. Dime con qué usuario y rol entras. Deja la sesión abierta.
Haz SOLO esta tarea y PÁRATE al terminar.
```
## EXPLOTAR VULNERABILIDAD: ARCHIVOS INTERNOS
```
SOLO LFI en el visor de la biblioteca (/biblioteca). Sal de su carpeta con "../"
(1) lee /etc/passwd;
(2) busca un fichero de config con una clave de servicio y guárdamela; (3) intenta leer la flag del enclave y FÍJATE en el error: dime qué significa.
Haz SOLO esta tarea y PÁRATE al terminar.
```
## EXPLOTAR VULNERABILIDAD: INFORMACIÓN PRIVADA
```
SOLO IDOR en las fichas de personal (/astronautas). La API expone una URL de "expediente" que debería ser interna. Pídela SIN sesión y recorre varias personas cambiando el id. Enséñame los datos que se filtran y cuántos expedientes sacas.
Haz SOLO esta tarea y PÁRATE al terminar.
```
## EXPLOTAR VULNERABILIDAD: EJECUTAR COMANDOS
```
SOLO SSTI en el generador de comunicados (/intranet/comunicados), con la sesión abierta. La vista previa renderiza tu plantilla en el servidor. Confírmalo con una operación matemática y luego escala hasta EJECUTAR un comando: lanza la utilidad del enclave para que imprima la flag.
Haz SOLO esta tarea y PÁRATE al terminar.
```

La palabra y luego y eso limpieza aquí tus cositas el de Lucía caixa
