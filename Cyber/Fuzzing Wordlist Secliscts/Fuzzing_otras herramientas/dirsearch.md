# dirsearch

*Con -x excluyo las peticiones con el numero del status code 403, en este caso las peticiones en las que el servidor se niega a responder*
```python
python3 dirsearch.py -u <URL> -e <EXTENSIONS> 
Ejemplo
python3 dirsearch.py -u http://10.10.10.185/ -x 403
```



[DIRSEARCH: Aprende a Buscar Directorios WEB con PYTHON y Kali Linux 2021.1](http://youtube.com/watch?v=f_S08EDH3o8)

Una herramienta avanzada de línea de comandos diseñada para la fuerza bruta de directorios y archivos en servidores web, también conocido como escáner de ruta web
<https://github.com/maurosoria/dirsearch>
sudo parrot-upgrade
sudo apt-get install dirsearch

* Instalar con PyPi: pip3 install dirsearch
* git clone <https://github.com/maurosoria/dirsearch.git>
* cd dirsearch/

Ejemplo
![[image.png|516]]




vemos que guarda el archivo en /usr/share/
home/unad/Documentos/magic

==Acerca de las extensiones, a diferencia de otras herramientas, dirsearch solo reemplaza la %EXT%palabra clave con extensiones de la marca -e==
