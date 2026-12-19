# 🎯 Guía de Vulnerabilidades — HackTheBox

**🏷️ `#vulnerability` / `#vulnerabilidad` · `#bugbounty` · `#pentesting` · `#HTB`**

> Tabla alfabética EN/ES para buscar rápido. Categoría + descripción corta en español simple.

---

## 📋 Tabla completa (A–Z)

| # | Vulnerability (EN) | Vulnerabilidad (ES) | Tipo | Descripción | 🏆 BB |
|---|-------------------|---------------------|------|-------------|-------|
| 1 | Anonymous/Guest Access | Acceso anónimo/invitado | 🔐 Auth | Entrar sin credenciales (SMB, FTP, servicios) | ❌ |
| 2 | Arbitrary File Read | Lectura arbitraria de archivos | 📂 File | Leer cualquier archivo del servidor | ✅ |
| 3 | Arbitrary File Upload | Subida arbitraria de archivos | 📂 File | Subir archivos sin restricción → RCE | ✅ |
| 4 | Arbitrary File Write | Escritura arbitraria de archivos | 📂 File | Escribir archivos en cualquier ruta | ✅ |
| 5 | Argument Injection | Inyección de argumentos | 💉 Injection | Inyectar argumentos en comandos/apps | ✅ |
| 6 | ASREPRoast | ASREPRoast | 🏰 AD | Crackear hash de usuario sin pre-auth Kerberos | ❌ |
| 7 | Autologon Credentials | Credenciales de autologin | 🔐 Auth | Credenciales guardadas para auto-login Windows | ❌ |
| 8 | Buffer Overflow | Desbordamiento de búfer | 💥 Memory | Desbordar buffer → ejecutar código arbitrario | ❌ |
| 9 | Business Logic | Lógica de negocio | 🧠 Logic | Explotar fallos en la lógica de la app | ✅ |
| 10 | Clear Text Credentials | Credenciales en texto claro | 🔐 Auth | Passwords visibles sin cifrar | ❌ |
| 11 | Code Execution | Ejecución de código | 💻 RCE | Ejecutar código arbitrario en el servidor | ✅ |
| 12 | Code Injection | Inyección de código | 💉 Injection | Inyectar código interpretado por la app | ✅ |
| 13 | Command Execution | Ejecución de comandos | 💻 RCE | Ejecutar comandos del sistema operativo | ✅ |
| 14 | Confused Deputy | Confused Deputy | 🧠 Logic | Confundir a un proceso con más privilegios | ❌ |
| 15 | CORS Misconfiguration | Mala config. de CORS | 🌐 Web | Permitir origenes externos en peticiones AJAX | ✅ |
| 16 | CRLF Injection | Inyección CRLF | 💉 Injection | Inyectar saltos de línea en cabeceras HTTP | ✅ |
| 17 | Cross Protocol Scripting | Scripting entre protocolos | 🌐 Web | Ejecutar scripts entre distintos protocolos | ❌ |
| 18 | CSRF | Falsificación de petición cruzada | 🌐 Web | Forzar al usuario a ejecutar acciones no deseadas | ✅ |
| 19 | CSWH | Secuestro de WebSocket | 🌐 Web | Robar sesión WebSocket entre sitios | ✅ |
| 20 | Cypher Injection | Inyección Cypher | 💉 Injection | Inyectar consultas en bases de datos grafo (Neo4j) | ❌ |
| 21 | DCSync | DCSync | 🏰 AD | Simular replicación DC y robar hashes AD | ❌ |
| 22 | Default Credentials | Credenciales por defecto | 🔐 Auth | User/pass por defecto del fabricante | ✅ |
| 23 | Deserialization | Deserialización | 💉 Injection | Manipular objetos serializados → RCE | ✅ |
| 24 | Directory Listing | Listado de directorios | 📂 File | Ver todos los archivos de un directorio | ✅ |
| 25 | Directory Traversal | Traversal de directorios | 📂 File | Escapar del directorio raíz (`../`) | ✅ |
| 26 | DLL Hijacking | Secuestro de DLL | 🪟 Win | Cargar DLL maliciosa en lugar de la legítima | ❌ |
| 27 | DNS Tunneling / DGA | Tunelización DNS | 🌐 Network | Exfiltrar datos por consultas DNS | ❌ |
| 28 | Double Spent Attack | Doble gasto | ₿ Blockchain | Gastar la misma criptomoneda dos veces | ❌ |
| 29 | Double-Fetch | Doble lectura | 💥 Memory | Leer recurso dos veces → condición de carrera | ❌ |
| 30 | Double-Free | Doble liberación | 💥 Memory | Liberar memoria dos veces → corrupción | ❌ |
| 31 | Execution After Redirect (EAR) | Ejecutar tras redirección | 🌐 Web | Ejecutar código después de un redirect | ✅ |
| 32 | File System Configuration | Config. de sistema archivos | ⚙️ Config | Permisos incorrectos en el sistema de archivos | ❌ |
| 33 | Format String | Cadena de formato | 💥 Memory | Leer/escribir memoria con `%s`, `%x`, etc. | ❌ |
| 34 | Golden Ticket | Golden Ticket | 🏰 AD | Forjar ticket Kerberos como Domain Admin | ❌ |
| 35 | Group Membership | Membresía de grupo | 🔐 Auth | Usuario en grupo privilegiado (lxd, docker, admin) | ❌ |
| 36 | Hard-coded Credentials | Credenciales hardcodeadas | 🔐 Auth | Passwords escritas en código fuente | ✅ |
| 37 | Heap Overflow | Desbordamiento de heap | 💥 Memory | Desbordar memoria dinámica (heap) | ❌ |
| 38 | Host Header Injection | Inyección cabecera Host | 🌐 Web | Manipular cabecera Host → cache poisoning | ✅ |
| 39 | HQL Injection | Inyección HQL | 💉 Injection | Inyectar consultas Hibernate (Java) | ❌ |
| 40 | HTML Injection | Inyección HTML | 🌐 Web | Inyectar HTML arbitrario en la página | ✅ |
| 41 | HTTP Header Injection | Inyección cabeceras HTTP | 🌐 Web | Inyectar cabeceras HTTP maliciosas | ✅ |
| 42 | HTTP Parameter Pollution | Contaminación parámetros HTTP | 🌐 Web | Enviar mismo parámetro múltiples veces | ✅ |
| 43 | HTTP Request Smuggling | Contrabando HTTP | 🌐 Web | Confundir proxies con requests malformadas | ✅ |
| 44 | IDOR | Referencia directa a objetos | 🔐 Auth | Acceder a recursos ajenos cambiando IDs | ✅ |
| 45 | Improper Input Validation | Validación de entrada pobre | 🧠 Logic | No sanitizar entrada del usuario | ✅ |
| 46 | Information Disclosure | Divulgación de información | 📂 Info | Filtrar datos sensibles (rutas, versiones, etc.) | ✅ |
| 47 | Insecure Design | Diseño inseguro | 🧠 Logic | Arquitectura de la app insegura de base | ✅ |
| 48 | Insecure Output Handling | Salida insegura | 🧠 Logic | No sanitizar salida antes de mostrarla | ❌ |
| 49 | Insecure Plugin Design | Plugins inseguros | 🧠 Logic | Plugin con diseño vulnerable | ❌ |
| 50 | Integer Overflow | Desbordamiento de entero | 💥 Memory | Número excede su límite → comportamiento inesperado | ❌ |
| 51 | Kerberoasting | Kerberoasting | 🏰 AD | Crackear hash de cuentas de servicio Kerberos | ❌ |
| 52 | Kernel Exploit | Exploit del kernel | 💻 RCE | Vulnerabilidad en el núcleo del SO | ❌ |
| 53 | LDAP Injection | Inyección LDAP | 💉 Injection | Manipular consultas LDAP | ✅ |
| 54 | LFI (Local File Inclusion) | Inclusión de archivo local | 📂 File | Incluir archivos locales del servidor | ✅ |
| 55 | LLMNR/NBT-NS Poisoning | Envenenamiento LLMNR | 🌐 Network | Interceptar tráfico de resolución de nombres | ❌ |
| 56 | Log Poisoning | Envenenamiento de logs | 📂 File | Inyectar código en logs → LFI → RCE | ✅ |
| 57 | Mass Assignment | Asignación masiva | 🧠 Logic | Modificar atributos no permitidos en formularios | ✅ |
| 58 | Memory Leak | Fuga de memoria | 💥 Memory | No liberar memoria → degradación/DoS | ❌ |
| 59 | Microsoft Office Memory Corruption | Corrupción memoria Office | 💥 Memory | Documento malicioso corrompe memoria Office | ❌ |
| 60 | Misconfiguration | Mala configuración | ⚙️ Config | Servicio mal configurado (puertos, permisos, etc.) | ✅ |
| 61 | NoSQL Injection | Inyección NoSQL | 💉 Injection | Inyectar consultas en MongoDB, CouchDB, etc. | ✅ |
| 62 | NTLM Relay | Relevo NTLM | 🌐 Network | Interceptar y reenviar autenticación NTLM | ❌ |
| 63 | Open Redirect | Redirección abierta | 🌐 Web | URL redirige a sitios externos arbitrarios | ✅ |
| 64 | Overpass-the-Hash | Overpass-the-Hash | 🏰 AD | Convertir hash NTLM en ticket Kerberos | ❌ |
| 65 | Pass-the-Hash (PtH) | Pass-the-Hash | 🏰 AD | Autenticarse con hash NTLM sin password | ❌ |
| 66 | Pass-the-Ticket | Pass-the-Ticket | 🏰 AD | Reutilizar tickets Kerberos robados | ❌ |
| 67 | Privilege Escalation | Escalada de privilegios | 🧗 Priv | Pasar de usuario normal a administrador/root | ❌ |
| 68 | Race Condition | Condición de carrera | 💥 Memory | Dos procesos acceden al mismo recurso a la vez | ✅ |
| 69 | Remote File Inclusion (RFI) | Inclusión remota de archivos | 📂 File | Incluir archivo externo → RCE | ✅ |
| 70 | RFI | (ver Remote File Inclusion) | 📂 File | — | ✅ |
| 71 | SMB Relay Attack | Relevo SMB | 🏰 AD | Interceptar y reutilizar autenticación SMB | ❌ |
| 72 | SMTP Injection | Inyección SMTP | 💉 Injection | Manipular cabeceras de email | ❌ |
| 73 | SQL Injection | Inyección SQL | 💉 Injection | Inyectar consultas SQL en la base de datos | ✅ |
| 74 | SSRF | Falsificación de petición del lado servidor | 🌐 Web | El servidor hace peticiones a recursos internos | ✅ |
| 75 | SSTI | Inyección de plantillas (Template) | 💉 Injection | Inyectar código en motores de plantillas | ✅ |
| 76 | Session Fixation | Fijación de sesión | 🌐 Web | Forzar una sesión conocida al usuario | ✅ |
| 77 | Silver Ticket | Silver Ticket | 🏰 AD | Forjar ticket Kerberos para un servicio específico | ❌ |
| 78 | Subdomain Takeover | Toma de subdominio | 🌐 Web | Registrar subdominio no usado → phishing | ✅ |
| 79 | Timing Attack | Ataque de temporización | 🧠 Logic | Medir tiempos de respuesta para adivinar datos | ❌ |
| 80 | Token Impersonation | Suplantación de token | 🪟 Win | Robar token de seguridad de otro usuario | ❌ |
| 81 | Use-After-Free | Uso después de liberar | 💥 Memory | Usar memoria ya liberada → ejecución | ❌ |
| 82 | Voice Cloning | Clonación de voz | 🤖 AI | Imitar voz con IA para ingeniería social | ❌ |
| 83 | Weak Authentication | Autenticación débil | 🔐 Auth | Mecanismo de login fácil de bypasear | ✅ |
| 84 | Weak Credentials | Credenciales débiles | 🔐 Auth | Passwords fáciles de adivinar | ✅ |
| 85 | Weak Cryptography | Criptografía débil | 🔐 Crypto | Algoritmo de cifrado roto o desactualizado | ✅ |
| 86 | Weak Permissions | Permisos débiles | ⚙️ Config | Archivos/carpetas con permisos demasiado abiertos | ✅ |
| 87 | Web Cache Poisoning | Envenenamiento de caché | 🌐 Web | Engañar al caché para servir contenido malicioso | ✅ |
| 88 | XPath Injection | Inyección XPath | 💉 Injection | Manipular consultas XML XPath | ❌ |
| 89 | XS-Leaks | Filtraciones entre sitios | 🌐 Web | Filtrar información a través de canales cruzados | ✅ |
| 90 | XS-Search | Búsqueda entre sitios | 🌐 Web | Adivinar datos mediante búsquedas entre orígenes | ✅ |
| 91 | XSS | Cross-Site Scripting | 🌐 Web | Inyectar JavaScript en páginas web | ✅ |
| 92 | XXE | Inyección XML Externa | 💉 Injection | Procesar entidades XML externas → LFI/SSRF | ✅ |
| 93 | Zone Transfer | Transferencia de zona DNS | 🌐 Network | Copiar toda la base de datos DNS de un dominio | ❌ |

---

---

## 🏆 Top Bug Bounty (solo las que pagan)

| #   | Vulnerability (EN)       | Vulnerabilidad (ES)            | Impacto  |
| --- | ------------------------ | ------------------------------ | -------- |
| 1   | IDOR                     | Referencia directa a objetos   | 🔴 Alto  |
| 2   | SSRF                     | Server-Side Request Forgery    | 🔴 Alto  |
| 3   | XSS                      | Cross-Site Scripting           | 🟡 Medio |
| 4   | SQL Injection            | Inyección SQL                  | 🔴 Alto  |
| 5   | Subdomain Takeover       | Toma de subdominio             | 🟡 Medio |
| 6   | Open Redirect            | Redirección abierta            | 🟢 Bajo  |
| 7   | CORS Misconfiguration    | Mala config. CORS              | 🟡 Medio |
| 8   | CRLF Injection           | Inyección CRLF                 | 🟡 Medio |
| 9   | CSRF                     | Cross-Site Request Forgery     | 🟡 Medio |
| 10  | Deserialization          | Deserialización                | 🔴 Alto  |
| 11  | HTTP Request Smuggling   | Contrabando HTTP               | 🔴 Alto  |
| 12  | Information Disclosure   | Divulgación de información     | 🟢 Bajo  |
| 13  | LFI                      | Local File Inclusion           | 🔴 Alto  |
| 14  | NoSQL Injection          | Inyección NoSQL                | 🔴 Alto  |
| 15  | Race Condition           | Condición de carrera           | 🟡 Medio |
| 16  | SSTI                     | Server-Side Template Injection | 🔴 Alto  |
| 17  | Web Cache Poisoning      | Envenenamiento de caché        | 🟡 Medio |
| 18  | XXE                      | Inyección XML Externa          | 🔴 Alto  |
| 19  | Business Logic           | Lógica de negocio              | 🟡 Medio |
| 20  | Mass Assignment          | Asignación masiva              | 🟡 Medio |
| 21  | Host Header Injection    | Inyección cabecera Host        | 🟡 Medio |
| 22  | HTML Injection           | Inyección HTML                 | 🟡 Medio |
| 23  | HTTP Parameter Pollution | Contaminación parámetros HTTP  | 🟢 Bajo  |
| 24  | Weak Authentication      | Autenticación débil            | 🟡 Medio |
| 25  | LDAP Injection           | Inyección LDAP                 | 🔴 Alto  |

> ✅ = Se ve en Bug Bounty (web/apps modernas)
> ❌ = No aplica (entornos internos, AD, binaries, etc.)

## 🧩 Leyenda de tipos

| Tipo | Color | Descripción |
|------|-------|-------------|
| 🌐 Web | Web | Vulnerabilidades de aplicaciones web |
| 💉 Injection | Inyección | Inyección de código/consultas |
| 💻 RCE | Ejecución | Ejecución remota de código/comandos |
| 📂 File | Archivos | Manipulación de archivos del sistema |
| 🔐 Auth | Autenticación | Fallos de autenticación/autorización |
| 💥 Memory | Memoria | Vulnerabilidades de gestión de memoria |
| 🧠 Logic | Lógica | Fallos de lógica de negocio/diseño |
| ⚙️ Config | Configuración | Mala configuración de servicios |
| 🏰 AD | Active Directory | Ataques específicos de AD |
| 🌐 Network | Red | Ataques de red/infraestructura |
| 🪟 Win | Windows | Vulnerabilidades específicas de Windows |
| 🔐 Crypto | Criptografía | Debilidades criptográficas |
| 🤖 AI | IA | Ataques con inteligencia artificial |
| 🧗 Priv | Privilegios | Escalada de privilegios |
| ₿ Blockchain | Blockchain | Vulnerabilidades blockchain |

---

> 🔥 **Tip**: Usá `Cmd+F` o `Ctrl+F` y buscá por nombre EN o ES para encontrar rápido la vulnerabilidad que necesitás.