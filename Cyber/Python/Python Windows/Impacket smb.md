# Impacket smb

Se trata de una herramienta muy útil que sirve para levantar un servidor SMB para transferir ficheros entre la máquina objetivo y el servidor. Utilizar el servicio SMB para la transferencia de ficheros tiene varios beneficios, probablemente el más llamativo de cara al atacante es que podría llevarse a cabo la ejecución de payloads sin escribir en disco, es decir, realizar la ejecución del payload **«fileless» = sin  archivos**. Esto de hecho ya se ha explicado anteriormente en el post [Enumeración en Windows para Post-Explotación – Parte 5](https://thehackerway.com/2021/02/01/enumeracion-en-windows-para-post-explotacion-parte-5/).
Impacket es una colección de clases de Python para trabajar con protocolos de red. Impacket se enfoca en proporcionar acceso programático de bajo nivel a los paquetes y, para algunos protocolos (por ejemplo, SMB1-3 y MSRPC), la implementación del protocolo en sí. Los paquetes pueden construirse desde cero, así como analizarse a partir de datos sin procesar, y la API orientada a objetos simplifica el trabajo con jerarquías profundas de protocolos. La biblioteca proporciona un conjunto de herramientas como ejemplos de lo que se puede hacer dentro del contexto de esta biblioteca.

Puede encontrar una descripción de algunas de las herramientas en [el sitio web de código abierto de SecureAuth Labs](https://www.secureauth.com/labs/open-source-tools/impacket) .

**¿Qué es un payload?** En informática y telecomunicaciones es el conjunto de datos transmitidos útiles, que se obtienen de excluir cabeceras, metadatos, información de control y otros datos que son enviados para facilitar la entrega del mensaje.

* * *

```
impacket-smbserver smbFolder $(pwd) -smb2support
```

![[image.4.png]]

|     |     |
| --- | --- |
| **==sudo apt install python3-impacket==** |     |
| **==sudo apt install impacket-scripts==** | Este paquete contiene enlaces a secuencias de comandos impacket útiles. Es un paquete separado para mantener el paquete impacket de Debian y tener los scripts útiles en la ruta para Kali. <br><https://www.kali.org/tools/impacket-scripts/> |

<https://www.kali.org/tools/impacket/>

# ¿Qué es Impacket? <https://github.com/SecureAuthCorp/impacket>

Impacket es una colección de clases de Python para trabajar con protocolos de red. Impacket se centra en proporcionar acceso programático de bajo nivel a los paquetes y, para algunos protocolos (por ejemplo, SMB1-3 y MSRPC), la implementación del protocolo en sí. Los paquetes pueden construirse desde cero, así como analizarse a partir de datos sin procesar, y la API orientada a objetos simplifica el trabajo con jerarquías profundas de protocolos. La biblioteca proporciona un conjunto de herramientas como ejemplos de lo que se puede hacer dentro del contexto de esta biblioteca. <https://www.secureauth.com/labs/open-source-tools/impacket/>

**Version**
impacket-GetUserSPNs  
**Impacket v0.9.24.dev1+20210928.152630.ff7c521a - Copyright 2021 SecureAuth Corporation**

**Impacket v0.9.22 - Copyright 2020 SecureAuth Corporation**

==sudo apt purge impacket-scripts==
python3 -m pip install
sudo apt search impacket

* * *

1. agarra <https://github.com/SecureAuthCorp/impacket/releases/tag/impacket_0_9_22>

git clone <https://github.com/SecureAuthCorp/impacket.git>  /opt/impacket

sudo python3 ./setup.py install
sudo pip3 install -r /opt/impacket/requirements.txt

1. cd impacket
2. sudo pip3 install
3. ejemplos de cd
4. python3 [GetNPUSers.py](http://GetNPUSers.py)

![[image.3.png]]
impacket-GetADUsers

python3 -m pip install pipx
**python3 -m pip install --user pipx**

python3 -m pipx ensurepath

![[image.png]]![[image.1.png]]![[image.2.png]]
