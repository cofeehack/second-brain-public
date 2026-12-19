# virtualenv

[https://www.dabapps.com/blog/introduction-to-pip-and-virtualenv-python/](https://www.dabapps.com/blog/introduction-to-pip-and-virtualenv-python/++)
<https://github.com/1nf1n17yk1ng/MS17-010_CVE-2017-0143>
<https://www.dabapps.com/blog/introduction-to-pip-and-virtualenv-python/>

[virtualenv](http://www.virtualenv.org/) resuelve un problema muy específico: permite que varios proyectos de Python que tienen requisitos _diferentes_ (y a menudo _conflictivos_ ) coexistan en la misma computadora.

Instalar
```
sudo pip install virtualenv
```

```
virtualenv -p python2 venv
source venv/bin/activate
pip install impacket
pip install pycrypto
```

```
virtualenv -p python decryptor.py
```
