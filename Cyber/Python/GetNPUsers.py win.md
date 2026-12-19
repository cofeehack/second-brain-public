# GetNPUsers.py

|     |     |
| --- | --- |
| GetNPUsers.py | Se puede utilizar el script [GetNPUsers.py de impacket](https://github.com/SecureAuthCorp/impacket/blob/master/examples/GetNPUsers.py) para recolectar mensajes AS\_REP sin pre-autenticación desde una máquina Linux. Los siguientes comandos permiten utilizar una lista de usuarios o dadas una credenciales, realizar una consulta LDAP para obtener usuarios sobre los que realizar el ataque: |
|     |     |

```bash
Request TGTs for users in a file

GetNPUsers.py contoso.com/ -no-pass -usersfile users.txt
```
