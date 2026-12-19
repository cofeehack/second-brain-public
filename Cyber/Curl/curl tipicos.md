*RESCATAR LA COOKI*
~~~js
curl -v "http://154.57.164.71:31990/index.php" 2>&1 | grep PHPSESSID

curl -v "https://academy.hackthebox.com" 2>&1 | grep PHPSESSID
https://academy.hackthebox.com
~~~


~~~bash
curl -s https://3s76xs9x3w.lab.bblabs.es/search/ | grep -i flag
~~~

~~~bash
curl -I http://154.57.164.79:32186
HTTP/1.1 200 OK
Date: Fri, 24 Jul 2026 19:26:30 GMT
Server: Apache/2.4.41 (Ubuntu)
Content-Type: text/html; charset=UTF-8
~~~

# 🌐 HTTP Headers - Resumen Rápido

## ¿Qué son?

Información que viaja entre **cliente** (navegador/cURL) y **servidor**.

```
Cliente ── Request Headers ──► Servidor
Cliente ◄── Response Headers ── Servidor
```

---

# Headers importantes

| Header | Función |
|---------|----------|
| **Host** | Dominio o IP destino |
| **User-Agent** | Identifica el cliente |
| **Cookie** | Mantiene la sesión |
| **Authorization** | Envía credenciales o tokens |
| **Accept** | Contenido que acepta el cliente |
| **Content-Type** | Tipo de contenido (HTML, JSON, PDF...) |
| **Content-Length** | Tamaño del contenido |
| **Server** | Servidor y versión (Apache, Nginx...) |
| **Set-Cookie** | Crea cookies |
| **CSP** | Protege contra XSS |

---

# cURL

```bash
# Solo headers
curl -I http://IP

# Headers + Body
curl -i http://IP

# Request + Response completos
curl -v http://IP

# Cambiar User-Agent
curl -A "Mozilla/5.0" http://IP

# Agregar un header
curl -H "Header: Valor" http://IP
```

Permite ver:

- Request Headers
- Response Headers
- Cookies
- Método HTTP
- Código HTTP
---
# Lo imprescindible para HTB

- **Host** → ¿A qué servidor voy?
- **User-Agent** → ¿Quién soy?
- **Cookie** → Mi sesión.
- **Authorization** → Mi autenticación.
- **Server** → Tecnología del servidor.
- **Content-Type** → Tipo de datos.
- **`curl -I`** → Solo headers.
- **`curl -v`** → Toda la comunicación HTTP.

# 🌐 HTTP Headers - Cheat Sheet

## ¿Qué son?

Información que intercambian el **cliente** y el **servidor**.

```
Cliente ──► Request Headers ──► Servidor
Cliente ◄── Response Headers ◄── Servidor
```

---

# Tipos de Headers

### 📌 General
- `Date` → Fecha y hora.
- `Connection` → `keep-alive` o `close`.

### 📌 Request (Cliente → Servidor)
- `Host` → Dominio/IP.
- `User-Agent` → Navegador o herramienta.
- `Cookie` → Sesión.
- `Authorization` → Credenciales/Token.
- `Accept` → Contenido aceptado.

### 📌 Response (Servidor → Cliente)
- `Server` → Servidor y versión.
- `Set-Cookie` → Crea cookies.
- `WWW-Authenticate` → Tipo de autenticación.

### 📌 Entity
- `Content-Type` → Tipo de contenido.
- `Content-Length` → Tamaño.
- `Content-Encoding` → Compresión.

### 📌 Security
- `Content-Security-Policy (CSP)` → Mitiga XSS.
- `Strict-Transport-Security (HSTS)` → Fuerza HTTPS.
- `Referrer-Policy` → Controla el header `Referer`.

---

# cURL
## Solo Headers

```bash
curl -I http://IP
```
## Headers + Body
```bash
curl -i http://IP
```

## Request + Response completas
```bash
curl -v http://IP
```

## Cambiar User-Agent
```bash
curl -A "Mozilla/5.0" http://IP
```

## Agregar Header personalizado

```bash
curl -H "Authorization: Bearer TOKEN" http://IP
```

---

# DevTools

```
F12 → Network → Seleccionar petición → Headers
```

Permite ver:

- Request Headers
- Response Headers
- Cookies
- Código HTTP
- Método HTTP

---

'peticiones'  creacion de usuario 

```bash
curl -s -X POST "http://internal 01.bart.htb/simple_chat/register.php" -d 'uname=andres123&passwd=andres123$!'
```


\'sudo apt-get install sed'

https://www.solvetic.com/tutoriales/article/8881-como-usar-comando-sed-en-linux-ejemplos/





# Lo imprescindible para HTB

- **Host** → ¿A qué servidor voy?
- **User-Agent** → ¿Quién hace la petición?
- **Cookie** → Mantiene la sesión.
- **Authorization** → Autenticación.
- **Server** → Tecnología del servidor.
- **Content-Type** → Tipo de contenido.
- **`curl -I`** → Solo headers.
- **`curl -v`** → Request + Response completas.
- **F12 → Network** → Ver todo el tráfico HTTP.

