# crackmapexec

**Valirdar posible contraseña**

**Ejemplo**
crackmapexec smb 10.10.10.63 -u 'administrator' -H 'e0fb1fb85756c24235ff238cbe81fe00'

* * *

**Instalacion**

**CrackMapExec: post-explotación para entornos Active Directory. CrackMapExec o CME es una herramienta diseñada para la post-explotación, su principal característica es que permite hacer movimientos laterales dentro una red local. Pero también tiene muchas opciones de uso, ya que usa módulos y funcionalidades externas.**
<https://github.com/byt3bl33d3r/CrackMapExec/wiki/Installation>            paso a paso
<https://mpgn.gitbook.io/crackmapexec/getting-started/installation/installation-on-unix>
<https://github.com/s0wr0b1ndef/CrackMapExec>        este tiene el    [setup.py](http://setup.py)

apt install crackmapexec

**buenas gente, alguien sabe como instalar CRACKMAPEXEC en parrot? Me da un error al instalar**
**1 #~ apt-get install -y libssl-dev libffi-dev python-dev build-essential**
**2 #~ git clone --recursive <https://github.com/byt3bl33d3r/CrackMapExec>**
**3 #~ cd CrackMapExec**
**4 # ~ poetry install**
**5 # ~ poetry run crackmapexec** Al correr el paso
**4 , me da el siguiente error zsh: command not found: poetry Muchas gracias slds.-**

* git clone --recursive <https://github.com/byt3bl33d3r/CrackMapExec>
*                                           https://github.com/byt3bl33d3r/CrackMapExec
* entrar a la carpeta
* cd [CrackMapExec](https://github.com/byt3bl33d3r/CrackMapExec)
* poetry install
* poetry run crackmapexec
* **apt-get install -y libssl-dev libffi-dev python-dev build-essential**
* **ls**

![[image.png]]

* python [setup.py](http://setup.py) install  ==no coje este comando==
* **CrackMapExec**
* **apt install cme**       es un módulo de python //  remuevelo : **sudo apt purge cme**
* **cme** 
* ==pip3 install cracmapexec==
	
* python3 get-pip.py

* * *

**Pipx**
==Se recomienda encarecidamente que utilice Pipx para instalar CME, ya que aísla todas sus dependencias y elimina el 90% de todos los problemas que normalmente encontrará al instalarlo de esta manera.==
<https://github.com/pypa/pipx>

python3 -m pip install pipx
pipx ensurepath
pipx install crackmapexec
Que utilizando poetry tuve errores
Se utiliza usando \* cme \*

apt install pipx  
apt install pip3
sudo apt install python3-pip
ERROR: You must give at least one requirement to install (see "pip help install")

pip3 install --upgrade pip3

* * *

* $HOME/.local/bin para Unix
* %APPDATA%\\Python\\Scripts en Windows

Si este directorio no está en su PATH, deberá agregarlo manualmente si desea invocar Poetry con simplemente poetry.

<https://latesthackingnews.com/2018/09/07/crackmapexec-post-exploitation-tool-for-active-directory-networks/>
pipenv install
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager. It is reco
mmended to use a virtual environment instead: <https://pip.pypa.io/warnings/venv>     
sudo apt-get install python3-venv
2\. python3 -m pip install --user pipx
3\. pipx ensurepath
**==4\. pipx install crackmapexec==**
**==pipx install crackmapexec --force==**          ==funciono==
**==pip3 install crackmapexec --force==**

Luego reinstala otra vez:

pipx install crackmapexec --force

1. sudo apt-get install python3-venv && sudo apt purge cme && pipx install crackmapexec --force (editado)

* * *

[install-poetry.py](http://install-poetry.py)
[install-poetry.p](http://install-poetry.py)y
ir  a tools
```
# Bash
poetry completions bash > /etc/bash_completion.d/poetry.bash-completion
```

```
poetry python install-poetry.py
pip install --user poetry  funciono :)
```
install-poetry

Alternativamente, puede usar la ruta completa poetrypara usarlo.

Una vez que Poetry está instalado, puede ejecutar lo siguiente:

instalacion de  <https://python-poetry.org/docs/>       
Advertencia : El [get-poetry.py](http://get-poetry.py)instalador anterior ahora está obsoleto, si lo está utilizando actualmente, debe migrar al nuevo [install-poetry.py](http://install-poetry.py)instalador compatible .

El instalador instala la poetryherramienta en el bindirectorio de Poetry . Esta ubicación depende de su sistema:
