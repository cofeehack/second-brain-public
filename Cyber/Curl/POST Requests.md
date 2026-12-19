## Solicitud POST

Para enviar una solicitud `POST`, debemos añadir la opción `-X POST` a nuestro comando, y este debería enviar una solicitud `POST`:

~~~js
`EDWINBMX13@htb[/htb]$ curl -s http://SERVER_IP:PORT/ -X POST`
~~~

Consejo: Añadimos la opción "-s" para reducir el desorden en la respuesta con datos innecesarios

Sin embargo, una solicitud `POST` normalmente contiene datos `POST`. Para enviar datos, podemos usar la opción "`-d "param1=sample"`" e incluir nuestros datos para cada parámetro, como se muestra a continuación:
```js
EDWINBMX13@htb[/htb]$ curl -s http://SERVER_IP:PORT/ -X POST -d "param1=sample"
```

Ahora que sabemos cómo usar `cURL` para enviar solicitudes `POST` básicas, en la siguiente sección, utilizaremos esto para replicar lo que `server.js` está haciendo para entender mejor su propósito.
____

**Categoría:** Fundamentos HTTP

> [!tip]- Resumen
> Las apps web usan **POST** cuando necesitan mandar archivos o datos sin exponerlos en la URL. A diferencia de GET, los parámetros van en el **body** de la request, no en la URL — esto evita que queden logueados en la URL, permite mandar más datos (sin el límite de ~2000 caracteres de una URL), y soporta datos binarios sin tanto encoding.
>
> Dos formatos comunes de body: **form-urlencoded** (`username=admin&password=admin`) para logins clásicos, y **JSON** (`{"search":"london"}`) para APIs modernas — el `Content-Type` header define cuál es.
>
> Al hacer login exitosamente, el servidor manda una cookie de sesión (`Set-Cookie: PHPSESSID=...`). Esa cookie sola alcanza para autenticarte después, sin volver a mandar usuario/contraseña — por eso robar cookies es tan valioso en ataques como XSS.

## Comandos clave

**Login con form-urlencoded:**
```bash
curl -X POST -d 'username=admin&password=admin' http://<SERVER_IP>:<PORT>/
```

**Ver la cookie devuelta:**
```bash
curl -X POST -d 'username=admin&password=admin' http://<SERVER_IP>:<PORT>/ -i
```

**Reusar cookie (dos formas):**
```bash
curl -b 'PHPSESSID=c1nsa6op7vtk7kdis7bcnbadf1' http://<SERVER_IP>:<PORT>/
curl -H 'Cookie: PHPSESSID=c1nsa6op7vtk7kdis7bcnbadf1' http://<SERVER_IP>:<PORT>/
```

**POST con JSON (ej. función de búsqueda):**
```bash
curl -X POST -d '{"search":"london"}' -b 'PHPSESSID=c1nsa6op7vtk7kdis7bcnbadf1' -H 'Content-Type: application/json' http://<SERVER_IP>:<PORT>/search.php
```

> [!bug]- Ejercicios pendientes
> - [ ] Repetir la request de búsqueda sin cookie ni `Content-Type` — ver qué cambia
> - [ ] Probar distintas ciudades vía Fetch o curl directo a `search.php`

> [!tip]- Atajos DevTools
> **Copy as cURL** · **Copy Request Headers** (para ver `Content-Type` real) · **Copy as Fetch** (pegar en Console, `Ctrl+Shift+K`)

---
**Fuente:** HTB Academy — módulo Solicitudes Web
**Relacionado:** [[GET - Fundamentos HTTP]]

