# RPCenum

<https://github.com/s4vitar/rpcenum>

|     |     |
| --- | --- |
| **forest** | <https://www.youtube.com/watch?v=OxLeD1x3nRc>  minuto 1:02 |
|     |     |

```
Uso: rpcenum

e) Enumeration Mode

DUsers (Domain Users)
DUsersInfo (Domain Users with info)
DAUsers (Domain Admin Users)
DGroups (Domain Groups)
All (All Modes)

i) Host IP Address

h) Show this help pannel
```

Herramienta en Bash ideal para efectuar una enumeración básica y extraer la información más relevante de un dominio vía rpcclient.

Esta utilidad nos permitirá obtener la siguiente información de un dominio:

* Usuarios del dominio
* Usuarios del dominio con información
* Usuarios administradores del dominio
* Grupos del dominio
	

```
./rpcenum -e All -i 10.10.10.161
```

## Vulnerability Assessment
