




```python
nmap --script "vuln and safe" -p445 10.10.10.4 -oN smbScan
```

`discovery`

Estos scripts intentan descubrir activamente más sobre la red consultando registros públicos, dispositivos habilitados para SNMP, servicios de directorio y similares. Los ejemplos incluyen `html-title`(obtiene el título de la ruta raíz de los sitios web), `smb-enum-shares`(enumera los recursos compartidos de Windows) y `snmp-sysdescr`(extrae los detalles del sistema a través de SNMP).

`dos`

Los scripts de esta categoría pueden provocar una denegación de servicio. A veces, esto se hace para probar la vulnerabilidad a un método de denegación de servicio, pero más comúnmente es un efecto secundario no deseado por necesidad de probar una vulnerabilidad tradicional. Estas pruebas a veces bloquean servicios vulnerables.

`exploit`

Estos scripts tienen como objetivo explotar activamente alguna vulnerabilidad. Los ejemplos incluyen `jdwp-exec`y `http-shellshock`.

`external`

Los scripts de esta categoría pueden enviar datos a una base de datos de terceros u otro recurso de red. Un ejemplo de esto es `whois-ip`, que realiza una conexión a servidores whois para conocer la dirección del objetivo. Siempre existe la posibilidad de que los operadores de la base de datos de terceros registren cualquier cosa que les envíe, que en muchos casos incluirá su dirección IP y la dirección del objetivo. La mayoría de los scripts involucran tráfico estrictamente entre la computadora de escaneo y el cliente; cualquiera que no se coloca en esta categoría.

`fuzzer`

Esta categoría contiene scripts que están diseñados para enviar al software del servidor campos aleatorios o inesperados en cada paquete. Si bien esta técnica puede ser útil para encontrar errores y vulnerabilidades no descubiertos en el software, es un proceso lento y requiere mucho ancho de banda. Un ejemplo de una secuencia de comandos en esta categoría es `dns-fuzz`, que bombardea un servidor DNS con solicitudes de dominio ligeramente defectuosas hasta que el servidor se bloquea o transcurre un límite de tiempo especificado por el usuario.

`intrusive`

Estos son scripts que no se pueden clasificar en la `safe`categoría porque los riesgos son demasiado altos de que bloqueen el sistema de destino, usen recursos significativos en el host de destino (como el ancho de banda o el tiempo de CPU) o que los usuarios del destino los perciban como maliciosos. administradores del sistema. Los ejemplos son `http-open-proxy`(que intenta utilizar el servidor de destino como un proxy HTTP) y `snmp-brute`(que intenta adivinar la cadena de comunidad SNMP de un dispositivo mediante el envío de valores comunes como `public`, `private`y `cisco`). A menos que un script esté en la `version`categoría especial, debe clasificarse como `safe`o `intrusive`.

`malware`

Estos scripts prueban si la plataforma de destino está infectada por malware o puertas traseras. Los ejemplos incluyen `smtp-strangeport`, que vigila los servidores SMTP que se ejecutan en números de puerto inusuales, y `auth-spoof`, que detecta demonios de suplantación de identidad que brindan una respuesta falsa incluso antes de recibir una consulta. Ambos comportamientos se asocian comúnmente con infecciones de malware.

`safe`

Las secuencias de comandos que no fueron diseñadas para colapsar los servicios, usar grandes cantidades de ancho de banda de red u otros recursos, o explotar agujeros de seguridad se clasifican como `safe`. Es menos probable que ofendan a los administradores remotos, aunque (al igual que con todas las demás funciones de Nmap) no podemos garantizar que nunca causen reacciones adversas. La mayoría de estos realizan un descubrimiento de red general. Los ejemplos son `ssh-hostkey`(recupera una clave de host SSH) y `html-title`(obtiene el título de una página web). Los scripts en la `version`categoría no están categorizados por seguridad, pero cualquier otro script que no esté en `safe`debe colocarse en `intrusive`.

`version`

Los scripts de esta categoría especial son una extensión de la función de detección de versiones y no se pueden seleccionar de forma explícita. Se seleccionan para ejecutarse solo si `-sV`se solicitó la detección de versión ( ). Su salida no se puede distinguir de la salida de detección de versión y no producen resultados de script de host o servicio. Los ejemplos son `skypev2-version`, `pptp-version`y `iax2-version`.

`vuln`

Estos scripts verifican vulnerabilidades específicas conocidas y, en general, solo informan los resultados si se encuentran. Los ejemplos incluyen `realvnc-auth-bypass`y `afp-path-vuln`.
```