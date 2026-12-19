~~~


~~~


tienes varias formas, puedes abrir un servidor smb en tu parrot con impacket-smbserver y conectarte desde el explorador de archivos de windows poniendo en la barra de búsqueda \\ip de la vm\nombre de la carpeta.  

También puedes abrir un servidor con Python en tu Windows y mediante wget ir cogiendo archivos.

También puedes descargarte un binario estático de netcat para Windows, ponerlo en escucha con nc -nlvp 9001 < archivo que quieras transferir y desde parrot hacer nc [ip del windows] [puerto en el que escucha] > archivo de salida

O montarte un FTP en Linux y desde windows conectarte y con el comando put ir metiendo archivos

Bonus: Te pones el portapapeles compartido y mediante el comando type ves el archivo y vas copiandolo a la VM, puedes encodearlo en base64 para que sea más seguro (editado)