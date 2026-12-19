# oracle

* * *

**Puerto 1521** oracle-tns Attacke con ODAT

<https://github.com/quentinhardy/odat>

ODAT (Oracle Database Attacking Tool) es una herramienta de prueba de penetración de código abierto que prueba la seguridad de las bases de datos Oracle de forma remota .

Ejemplos de uso de ODAT:

* Tiene una base de datos de Oracle escuchando de forma remota y desea encontrar SID y credenciales válidos para conectarse a la base de datos .
* Tiene una cuenta de Oracle válida en una base de datos y desea escalar sus privilegios para convertirse en DBA o SYSDBA
* Tiene una cuenta de Oracle y desea ejecutar comandos del sistema (por ejemplo , shell inverso ) para avanzar en el sistema operativo que aloja la base de datos.

Probado en Oracle Database 10g , 11g , 12c , 18c y 19c .

* * *

```
all              to run all modules in order to know what it is possible to do
    tnscmd            to communicate with the TNS listener
    tnspoison        to exploit TNS poisoning attack (SID required)
    sidguesser        to know valid SIDs ----------conocer los SID válidos
    snguesser        to know valid Service Name(s)
    passwordguesser  to know valid credentials
    utlhttp          to send HTTP requests or to scan ports
    httpuritype      to send HTTP requests or to scan ports
    utltcp            to scan ports
    ctxsys            to read files
    externaltable    to read files or to execute system commands/scripts
    dbmsxslprocessor  to upload files
    dbmsadvisor      to upload files
    utlfile          to download/upload/delete files
    dbmsscheduler    to execute system commands without a standard output
    java              to execute system commands
    passwordstealer  to get hashed Oracle passwords
    oradbg            to execute a bin or script
    dbmslob          to download files
    stealremotepwds  to steal hashed passwords thanks an authentication sniffing (CVE-2012-3137)
    userlikepwd      to try each Oracle username stored in the DB like the corresponding pwd
    smb              to capture the SMB authentication
    privesc          to gain elevated access
    cve              to exploit a CVE
    search            to search in databases, tables and columns
    unwrapper        to unwrap PL/SQL source code (no for 9i version)
    clean            clean traces and logs
optional arguments:
  -h, --help          show this help message and exit
  --version          show program's version number and exit
```

```
optional arguments:
  -h, --help                    show this help message and exit
  -v                            enable verbosity (-vv for more)
  --sleep TIMESLEEP              time sleep between each test or request (default: 0)
  --encoding ENCODING            output encoding (default: utf8)

connection options:
  -s SERVER                      server
  -p PORT                        port (Default 1521)
  -U USER                        Oracle username
  -P PASSWORD                    Oracle password
  -d SID                        Oracle System ID (SID)
  -n SERVICENAME                Oracle Service Name
  --client-driver CLIENT-DRIVER  Set client driver name (default: SQL*PLUS)
  --sysdba                      connection as SYSDBA
  --sysoper                      connection as SYSOPER

SID guesser options:
  --sids-min-size SIDS-MIN-SIZE  minimum size of SIDs for the bruteforce (default: 1)
  --sids-max-size SIDS-MAX-SIZE  maximum size of SIDs for the bruteforce (default: 2)
  --sid-charset SID-CHARSET      charset for the SID bruteforce (default: ABCDEFGHIJKLMNOPQRSTUVWXYZ)
  --sids-file FILE              file containing SIDs (default: resources/sids.txt)
  --no-alias-like-sid            no try listener ALIAS like SIDs (default: False)

output configurations:
  --no-color                    no color for output
  --output-file OUTPUTFILE      save results in this file
```

al arrancar este comando nos arroja el error crypto, nos indica que debemos instalar
```
python3 odat.py --help
```
**errror**
```
Traceback (most recent call last):
  File "/home/sara/Documentos/silo/content/odat/odat.py", line 54, in <module>
    from CVE_2012_3137 import CVE_2012_3137,runCVE20123137Module
  File "/home/sara/Documentos/silo/content/odat/CVE_2012_3137.py", line 9, in <module>
    from Crypto.Cipher import AES
ModuleNotFoundError: No module named 'Crypto'
```
**solucion  https://pypi.org/project/pycrypto/**
```
pip instalar pycrypto
```
