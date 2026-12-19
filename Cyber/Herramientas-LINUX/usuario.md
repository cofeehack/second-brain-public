# usuario

Tarea,  invetigar como funcionan los grupos
<https://linuxize.com/post/how-to-create-users-in-linux-using-the-useradd-command/>

Crear usuario

|                                                                                                                             |                                                            |
| --------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| sudo usermod -aG sudo **pentester**<br><br>cat /etc/passwd \| grep sh$<br><br>useradd -m pentester -G sudo -s /usr/bin/bash |                                                            |
| cat  /etc/shells                                                                                                            | ![[image.1.png]]                                           |
| echo $SHELL                                                                                                                 |                                                            |
| **Imprime usuarios**<br>cat /etc/passwd  \| grep "sh$"                                                                      | ![[image.2.png\|377]]![[image.3.png]]![[image.4.png\|571]] |

![[image.5.png]]

**creación de usuario**
![[image.6.png]]
**Contraseña**
![[image.7.png]]

crear grupo                                                                                                                                              otra manera

|     |     |
| --- | --- |
| ![[image.8.png]] | ![[image.9.png]] |
|     |     |

* * *

**2-Asignacion e interpretacion de permisos**

![[image.10.png]]

|     |     |     |     |
| --- | --- | --- | --- |
| **d** | r   | x   | x   |
| directorio | read | fichero = f executable | directorio = d<br>travesar |

        rwx              rwx            rwx
propietario    Grupos      otros

r lectura
w crear

los grupos se seupone que no pueden alterar o escribir
![[image.11.png]]
