# comandos
___instalaciones python___
>pip3 install -r requirements.txt 
>python3 setup.py install
>pip3 install -r requirements.txt
>

shebang python 
```Bash
#!/usr/bin/env python
#!/usr/local/bin/python
```
python -c "import sys; print(sys.executable)" muestra la ruta donde tenemos instalado el python

|                                                                                                                           |                                                         |
| ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| admin                                                                                                                     | eliminar todos los procesos de Python en ejecución      |
| netstat -tunap \| grep :80<br>netstat -tnlp<br>netstat -tunap<br>ss -nltp    <br>lsof -i:puerto  ver servicios de puertos | netstat -tunap \| grep :80<br>ps - faux  istar procesos |
| service apache2 start<br>netstat -tnlp<br>service openvpn restart<br>pkill openvpn  -----matar proceso vpn                |                                                         |

**pwdx** te indica la ruta adsoluta bajo la cual ese proceso que se corrio  corresponde al PID que le indicas 
ejemplo
```
pwdx 1164289
1164289: /home/sara/HTB/jail/content
```





