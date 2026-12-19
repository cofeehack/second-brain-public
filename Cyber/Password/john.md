 

<https://www.kali.org/tools/john/>

john --wordlist=/usr/share/wordlists/rockyou.txt hash

**Buscar la posicion del archivo**
```
grep -n "^xxxx$" /usr/share/wordlists/rockyou.txt
```

|     |     |
| --- | --- |
| **para ver ya después de desencriptado** | johns  .hash --show |
| **para eliminar las contraseñas guardadas** | cd /root/.john |
| **para eliminar** | rm john.pot |

![[image.png|575]]

**averiguar**
==locate ssh2john==

|     |     |
| --- | --- |
| ssh | **/usr/share/john/ssh2john.py** |
|     |     |

  **averiguar tipos de hash**

|     |     |
| --- | --- |
| **hash-identifier** |     |
| **hashid** |     |
