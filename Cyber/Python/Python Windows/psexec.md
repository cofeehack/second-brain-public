## psexec

<https://pypi.org/project/pypsexec/>

```
Esta biblioteca puede ejecutar comandos en un host de Windows remoto a través de Python. Esto significa que se puede ejecutar en cualquier host con Python y no requiere la presencia de archivos binarios o un sistema operativo específico. Utiliza SMB/RPC para ejecutar comandos de manera similar a la popular herramienta PsExec. Se pueden leer más detalles sobre esta herramienta en esta publicación de blog .
El contenedor ejecutable que se envía al servicio se basa en la biblioteca PAExec . PAExec es una aplicación gratuita, redistribuible y de código abierto equivalente a la aplicación PsExec de Microsoft . Este programa se almacena como binario en este paquete y se utiliza para ejecutar el servicio remoto e iniciar la ejecución del proceso.
Me gustaría agradecer a los desarrolladores de Power Admin por crear esta biblioteca, ya que la ha hecho mucho menos compleja de lo que hubiera sido.
```

**==Tecnica de pass the hack==**

Es importante tener en cuenta que hay varias versiones de PsExec que los operadores ofensivos usan para girar y moverse lateralmente. El primero es de la suite Sysinternals de Microsoft y permite a los usuarios ejecutar comandos interactivos (como powershell, vssadmin) sobre SMB utilizando canalizaciones con nombre.

Básicamente, esto funciona porque se conecta al recurso compartido ADMIN$ y carga un archivo psexesvc.exe. Luego, el administrador de control de servicios (sc) se usa para iniciar el servicio binario, crea una tubería con nombre en el host de destino y usa dicha tubería para operaciones de entrada y salida.

Es importante tener en cuenta que este comportamiento no está bloqueado por Cylance PROTECT, pero genera un registro con el nivel de riesgo informativo en el tablero. Se observa el mismo comportamiento con los dispositivos enSilo EDR y la protección de punto final de McAfee.

Ejecutando PsExec con credenciales:

**instalacion**

Para instalar la biblioteca y los scripts de ejemplo, descargue y extraiga el paquete y ejecute el siguiente comando desde el directorio donde se descomprimió la versión de Impacket:

```
pip install pypsexec
git clone https://github.com/SecureAuthCorp/impacket.git
cd impacket


```

psexec.py

impacket-psexec

```


```
