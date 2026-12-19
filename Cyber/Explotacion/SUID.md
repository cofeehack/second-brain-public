# SUID

<https://gtfobins.github.io/#>                       **linux**
==una lista actualizada de binarios de Unix que un atacante puede explotar para evitar las restricciones que tenga nuestro objetivo.==
<https://lolbas-project.github.io/>        **Windows**
==Windows en este repositorio tenemos el uso para ejecutar, compilar descargar con ejecutables propios del sistema operativo lo interesante de este sitio es que tenemos en la descripción en que sistema operativo se encuentra disponible el binario.==

* * *

**Genera llaves de SSH privadas y publicas desde la maquina victima con:**
ssh-keygen

Nota: Para hacerlas sin passphrase simplemente le das Enter.

**Transfiere la llave publica (falla)**
ssh-copy-id id\_rsa.pub theseus@10.10.10.185

**Transfiere la llave privada (falla)**
ssh-copy-id id\_rsa theseus@10.10.10.185

**Genera la llaves privada y publicas desde su maquina (ParrotOS):**
ssh-keygen
**1\. Luego lee la llave publica y copia el contenido con xclip:**
cat id\_rsa.pub | xclip -sel clip
**En la maquina victima (Magic) navega al directorio**
~/.ssh que es donde se almacenan las llaves de SSH por defecto (default)
cd ~/.ssh

**Luego anade la llave publica que creo en su maquina (ParrotOS) (mira arriba donde puse 1.)**
nano authorized\_keys

En SSH puedes permitir las llaves publicas en el archivo authorized\_keys, es por eso que lo crea y añade su llave publica, para que el entonces se pueda autenticar.

Es decir, cuando tu pones tu llaves publica (la que puedes compartir y debes compartir) por eso se llama publica pues se la añade al fichero authorized\_keys (el fichero donde se definen las llaves publicas) con eso la maquina acepta esa llave publica.

Como SSH utiliza una encripcion asynchronica es decir que depende de una llave publica y una llave privada.
![[HERRAMIENTAS/_resources/SUID.resources/message.txt]]
