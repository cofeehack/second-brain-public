# x HERRAMIENTAS

**Python** - Exploit Development, Web, y Red Teaming
**Ruby** - Metasploit y Protocolos
**C# y C ++** \- Windows Pentesting / Red Teaming

|     |     |
| --- | --- |
| **rpcclient** | El programa **rpcclient** ejecuta comandos administrativos usando Microsoft RPCs, el cual proporciona acceso a la interfaz de administración gráfica del usuario Windows (GUIs) para la administración de sistemas. Usualmente es utilizado por los usuarios más avanzados que entienden la complejidad de Microsoft RPCs. |
|     |     |

```
rpcclient $> enum
enumalsgroups              enumdomains                enumdrivers                enumkey                    enumports                  enumprocdatatypes         
enumdata                  enumdomgroups              enumforms                  enummonitors              enumprinters              enumprocs                 
enumdataex                enumdomusers              enumjobs                  enumpermachineconnections  enumprivs                  enumtrust
```

### **cewl**

CeWL (generador de listas de palabras personalizadas) es una aplicación ruby que aplica una URL determinada, hasta una profundidad específica, y devuelve una lista de palabras que luego se pueden usar para descifrar contraseñas como John the Ripper. Opcionalmente, CeWL puede seguir enlaces externos.
CeWL también puede crear una lista de direcciones de correo electrónico que se encuentran en los enlaces mailto. Estas direcciones de correo electrónico se pueden utilizar como nombres de usuario en acciones de fuerza bruta.

[00:05](https://www.youtube.com/watch?v=7z7So-2XVis&t=5s) - Repaso de conceptos, objetivos y anotaciones
[04:46](https://www.youtube.com/watch?v=7z7So-2XVis&t=286s) - Preparación de entorno de máquinas
[06:28](https://www.youtube.com/watch?v=7z7So-2XVis&t=388s) - Configurando el nano para que interprete syntaxis de PowerShell
[08:47](https://www.youtube.com/watch?v=7z7So-2XVis&t=527s) - Comienzo de nuestro script en PowerShell
[09:54](https://www.youtube.com/watch?v=7z7So-2XVis&t=594s) - Configuramos el banner de la herramienta
[15:16](https://www.youtube.com/watch?v=7z7So-2XVis&t=916s) - Configuramos el panel de ayuda para la herramienta
[22:26](https://www.youtube.com/watch?v=7z7So-2XVis&t=1346s) - Probamos el script en el DC
[23:55](https://www.youtube.com/watch?v=7z7So-2XVis&t=1435s) - Instalación de los servicios de dominio y configurando el dominio
[28:44](https://www.youtube.com/watch?v=7z7So-2XVis&t=1724s) - Detección y desinstalación del Windows Defender
[38:05](https://www.youtube.com/watch?v=7z7So-2XVis&t=2285s) - Cambiando el nombre del equipo
[43:25](https://www.youtube.com/watch?v=7z7So-2XVis&t=2605s) - Probamos el script en el DC
[47:39](https://www.youtube.com/watch?v=7z7So-2XVis&t=2859s) - Configuramos el script para que el equipo actúe como dominio
[53:02](https://www.youtube.com/watch?v=7z7So-2XVis&t=3182s) - Probamos el script en el DC y el equipo actúa como dominio
[57:25](https://www.youtube.com/watch?v=7z7So-2XVis&t=3445s) - Declaramos una serie de variables globales referentes a los usuarios
[59:35](https://www.youtube.com/watch?v=7z7So-2XVis&t=3575s) - Creación de la función ==createUsers== para crear usuarios a nivel de dominio
[1:07:45](https://www.youtube.com/watch?v=7z7So-2XVis&t=4065s) - Probamos en script en el DC
[1:09:54](https://www.youtube.com/watch?v=7z7So-2XVis&t=4194s) - Validamos que los usuarios han sido creados en el dominio
[1:13:46](https://www.youtube.com/watch?v=7z7So-2XVis&t=4426s) - Creación de la función ==createKerberoast==
[1:15:33](https://www.youtube.com/watch?v=7z7So-2XVis&t=4533s) - Creación de la función ==createASRepRoasta==
[1:19:16](https://www.youtube.com/watch?v=7z7So-2XVis&t=4756s) - Creación de la función ==createSMBRelay==
[1:22:44](https://www.youtube.com/watch?v=7z7So-2XVis&t=4964s)\- Creación de la función ==createAll==
[1:23:45](https://www.youtube.com/watch?v=7z7So-2XVis&t=5025s) - Probamos sl script en el DC para configurar todos los ataques
[1:25:18](https://www.youtube.com/watch?v=7z7So-2XVis&t=5118s) - Probamos el ataque SMB ==Relay==
[1:26:35](https://www.youtube.com/watch?v=7z7So-2XVis&t=5195s) - Desplegamos el ataque ==Kerberoasting==
[1:28:48](https://www.youtube.com/watch?v=7z7So-2XVis&t=5328s) - Desplegamos el ataque ==ASRepRoast==
[1:32:20](https://www.youtube.com/watch?v=7z7So-2XVis&t=5540s) - Ataque a través de ficheros ==SCF==
[1:34:18](https://www.youtube.com/watch?v=7z7So-2XVis&t=5658s) - Instalación de ==bloodhound y neo4j==
[1:34:39](https://www.youtube.com/watch?v=7z7So-2XVis&t=5679s) - Instalación de ==evil-winrm==
[1:35:00](https://www.youtube.com/watch?v=7z7So-2XVis&t=5700s) - Acceso al sistema por PowerShell mediante ==evil-winrm==
[1:37:46](https://www.youtube.com/watch?v=7z7So-2XVis&t=5866s) - Uso del SharpHound para generar un ZIP en el DC
[1:38:17](https://www.youtube.com/watch?v=7z7So-2XVis&t=5897s) - Análisis e interpretación de la información desde ==BloodHound==

- Herramienta: [[john|john]]
