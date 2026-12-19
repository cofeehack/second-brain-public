# gobuster

<https://www.kali.org/tools/gobuster/>

**Para encontrar subdominios de virtual hosting**
```js
gobuster vhost -u http://sneakycorp.htb -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
```

```js
gobuster dir -u http://10.10.10.191 -w /usr/share/wordlists/directory-list-2.3-small.txt -t 30 -x .html,.php,.txt,.js

-u: Le indico el objetivo
-w: El path del wordlist con el que quiero probar
-t: Los hilos con los que debe correr el proceso
-x: Las extensiones a buscar
```

**analizar subdominios**
```js
gobuster vhost -u http://cronos.htb -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -t 200


```

```js
  dir        Uses directory/file enumeration mode
  dns        Uses DNS subdomain enumeration mode
  fuzz        Uses fuzzing mode
  help        Help about any command
  s3          Uses aws bucket enumeration mode
  version    shows the current version
  vhost      Uses VHOST enumeration mode
Flags:
      --delay duration    Time each thread waits between requests (e.g. 1500ms)
  -h, --help              help for gobuster
      --no-error          Don't display errors
  -z, --no-progress      Don't display progress
  -o, --output string    Output file to write results to (defaults to stdout)
  -p, --pattern string    File containing replacement patterns
  -q, --quiet            Don't print the banner and other noise
  -t, --threads int      Number of concurrent threads (default 10)
  -v, --verbose          Verbose output (errors)
  -w, --wordlist string  Path to the wordlist
Use "gobuster [command] --help" for more information about a command.
```

###  mac ¿Quieres que la ruta `/usr/share/seclists` funcione de verdad en MAC?

Si quieres que los comandos que ves en los tutoriales funcionen sin cambiarlos, después de clonar el repo en el paso anterior, haz este "truco" (te pedirá tu clave de Mac):

```js
sudo mkdir -p /usr/local/share/seclists
sudo ln -s ~/tools/SecLists/* /usr/local/share/seclists/
```

Así, cuando uses la ruta `/usr/local/share/seclists/...` en Gobuster, el Mac sabrá exactamente dónde buscar.

¿Cuál de las dos opciones prefieres intentar primero? La de **GitHub** es la más segura de que funcionará a la primera.
___
```js
gobuster dir -u https://0a1c0017037987d8827d10ed004200bb.web-security-academy.net/ -w ~/tools/SecLists/Discovery/Web-Content/raft-small-files.txt -t 200 --no-error
```


*encontramos* `.git`
![[Pasted image 20260421162245.png]]____
_____


