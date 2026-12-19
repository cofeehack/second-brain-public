# FFUF - Manual de Referencia (v2.1.0-dev)

## OPCIONES HTTP

| Flag                              | Original (inglés)                                                                    | Explicación                                              |
| --------------------------------- | ------------------------------------------------------------------------------------ | -------------------------------------------------------- |
| `-H "Name: Value"`                | Header `"Name: Value"`, separated by colon. Multiple -H flags are accepted.          | Añade cabeceras HTTP personalizadas                      |
| `-X`                              | HTTP method to use                                                                   | Cambia el método HTTP (GET, POST, PUT...)                |
| `-b "NAME1=VALUE1; NAME2=VALUE2"` | Cookie data for copy as curl functionality                                           | Envía cookies en la petición                             |
| `-cc`                             | Client cert for authentication. Client key needs to be defined as well               | Certificado de cliente para autenticación (requiere -ck) |
| `-ck`                             | Client key for authentication. Client certificate needs to be defined as well        | Clave del certificado de cliente (requiere -cc)          |
| `-d`                              | POST data                                                                            | Datos para enviar en el cuerpo (POST)                    |
| `-http2`                          | Use HTTP2 protocol                                                                   | Usa protocolo HTTP/2                                     |
| `-ignore-body`                    | Do not fetch the response content                                                    | No descarga el cuerpo de la respuesta                    |
| `-r`                              | Follow redirects                                                                     | Sigue redirecciones automáticamente                      |
| `-raw`                            | Do not encode URI                                                                    | No codifica la URL                                       |
| `-recursion`                      | Scan recursively. Only FUZZ keyword is supported, and URL (-u) has to end in it      | Escanea directorios encontrados de forma recursiva       |
| `-recursion-depth`                | Maximum recursion depth                                                              | Límite de profundidad al escanear recursivamente         |
| `-recursion-strategy`             | Recursion strategy: "default" for redirect based, "greedy" to recurse on all matches | Cómo maneja la recursión                                 |
| `-replay-proxy`                   | Replay matched requests using this proxy                                             | Reenvía resultados a un proxy (ej. Burp)                 |
| `-sni`                            | Target TLS SNI, does not support FUZZ keyword                                        | Especifica el SNI de TLS                                 |
| `-timeout`                        | HTTP request timeout in seconds                                                      | Tiempo máximo de espera por petición (defecto: 10s)      |
| `-u`                              | Target URL                                                                           | URL objetivo (usa FUZZ para marcar posición)             |
| `-x`                              | Proxy URL (SOCKS5 or HTTP)                                                           | Proxy HTTP o SOCKS5 para las peticiones                  |

## OPCIONES GENERALES

| Flag | Original (inglés) | Explicación |
|------|-------------------|-------------|
| `-V` | Show version information | Muestra la versión de ffuf |
| `-ac` | Automatically calibrate filtering options | Calibra automáticamente filtros para evitar falsos positivos |
| `-acc` | Custom auto-calibration string. Can be used multiple times. Implies -ac | Texto personalizado para calibración automática |
| `-ach` | Per host autocalibration | Calibración automática por cada host |
| `-ack` | Autocalibration keyword (default: FUZZ) | Palabra clave para calibración automática |
| `-acs` | Custom auto-calibration strategies. Can be used multiple times. Implies -ac | Estrategias personalizadas para calibración |
| `-c` | Colorize output | Colorea la salida en terminal |
| `-config` | Load configuration from a file | Carga opciones desde un archivo |
| `-json` | JSON output, printing newline-delimited JSON records | Muestra resultados en formato JSON |
| `-maxtime` | Maximum running time in seconds for entire process | Tiempo máximo total de ejecución |
| `-maxtime-job` | Maximum running time in seconds per job | Tiempo máximo por cada trabajo |
| `-noninteractive` | Disable the interactive console functionality | Desactiva la consola interactiva (para scripts) |
| `-p` | Seconds of delay between requests, or a range of random delay | Delay entre peticiones (fijo o aleatorio) |
| `-rate` | Rate of requests per second | Límite de peticiones por segundo |
| `-s` | Do not print additional information (silent mode) | Modo silencioso: solo resultados, sin progreso |
| `-sa` | Stop on all error cases. Implies -sf and -se | Para al encontrar cualquier tipo de error |
| `-scraperfile` | Custom scraper file path | Archivo con reglas de scraping personalizadas |
| `-scrapers` | Active scraper groups (default: all) | Grupos de scraping activos |
| `-se` | Stop on spurious errors | Para si detecta errores esporádicos |
| `-search` | Search for a FFUFHASH payload from ffuf history | Busca un payload del historial de ffuf |
| `-sf` | Stop when > 95% of responses return 403 Forbidden | Para si más del 95% de respuestas son 403 |
| `-t` | Number of concurrent threads | Hilos concurrentes (defecto: 40, más = más rápido) |
| `-v` | Verbose output, printing full URL and redirect location with results | Muestra URL completa y redirecciones en resultados |

## OPCIONES DE MATCH (QUÉ MOSTRAR)

| Flag | Original (inglés) | Explicación |
|------|-------------------|-------------|
| `-mc` | Match HTTP status codes, or "all" for everything | Códigos HTTP a mostrar (defecto: 200-299,301,302,307,401,403,405,500) |
| `-ml` | Match amount of lines in response | Mostrar solo respuestas con X líneas |
| `-mmode` | Matcher set operator. Either of: and, or | Operador lógico entre matches: "and" u "or" |
| `-mr` | Match regexp | Mostrar solo respuestas que coincidan con una regex |
| `-ms` | Match HTTP response size | Mostrar solo respuestas con un tamaño específico |
| `-mt` | Match how many milliseconds to first response byte, greater or less than | Filtrar por tiempo de respuesta (> o < X ms) |
| `-mw` | Match amount of words in response | Mostrar solo respuestas con X palabras |

## OPCIONES DE FILTRO (QUÉ OCULTAR)

| Flag | Original (inglés) | Explicación |
|------|-------------------|-------------|
| `-fc` | Filter HTTP status codes from response. Comma separated list of codes and ranges | Ocultar respuestas con ciertos códigos HTTP |
| `-fl` | Filter by amount of lines in response. Comma separated list of line counts and ranges | Ocultar respuestas con X líneas |
| `-fmode` | Filter set operator. Either of: and, or | Operador lógico entre filtros: "and" u "or" |
| `-fr` | Filter regexp | Ocultar respuestas que coincidan con una regex |
| `-fs` | Filter HTTP response size. Comma separated list of sizes and ranges | Ocultar respuestas con un tamaño específico |
| `-ft` | Filter by number of milliseconds to first response byte, greater or less than | Ocultar por tiempo de respuesta (> o < X ms) |
| `-fw` | Filter by amount of words in response. Comma separated list of word counts and ranges | Ocultar respuestas con X palabras |

## OPCIONES DE ENTRADA

| Flag             | Original (inglés)                                                       | Explicación                                       |
| ---------------- | ----------------------------------------------------------------------- | ------------------------------------------------- |
| `-D`             | DirSearch wordlist compatibility mode. Used in conjunction with -e flag | Modo compatibilidad con DirSearch (se usa con -e) |
| `-e`             | Comma separated list of extensions. Extends FUZZ keyword                | Extensiones a probar (ej: .php,.txt,.bak)         |
| `-enc`           | Encoders for keywords, eg. 'FUZZ:urlencode b64encode'                   | Codificadores para las palabras clave             |
| `-ic`            | Ignore wordlist comments                                                | Ignora comentarios en la wordlist (líneas con #)  |
| `-input-cmd`     | Command producing the input. --input-num is required. Overrides -w      | Genera entradas con un comando (sustituye a -w)   |
| `-input-num`     | Number of inputs to test. Used in conjunction with --input-cmd          | Número de entradas a generar con --input-cmd      |
| `-input-shell`   | Shell to be used for running command                                    | Shell para ejecutar el comando de entrada         |
| `-mode`          | Multi-wordlist operation mode: clusterbomb, pitchfork, sniper           | Modo con múltiples wordlists                      |
| `-request`       | File containing the raw http request                                    | Archivo con una petición HTTP cruda para fuzzear  |
| `-request-proto` | Protocol to use along with raw request (default: https)                 | Protocolo para la petición cruda                  |
| `-w`             | Wordlist file path and keyword separated by colon                       | Ruta de la wordlist (ej: `/ruta:KEYWORD`)         |

## OPCIONES DE SALIDA

| Flag | Original (inglés) | Explicación |
|------|-------------------|-------------|
| `-debug-log` | Write all of the internal logging to the specified file | Guarda logs internos en un archivo |
| `-o` | Write output to file | Archivo para guardar los resultados |
| `-od` | Directory path to store matched results to | Carpeta para resultados individuales |
| `-of` | Output file format: json, ejson, html, md, csv, ecsv | Formato del archivo de salida |
| `-or` | Don't create the output file if we don't have results | No crear archivo si no hay resultados |

## EJEMPLOS DE USO

```
# Fuzzing básico de directorios
ffuf -w wordlist.txt -u https://ejemplo.com/FUZZ -mc all -fs 42 -c -v

# Fuzzing de cabecera Host
ffuf -w hosts.txt -u https://ejemplo.com/ -H "Host: FUZZ" -mc 200

# Fuzzing de JSON en POST
ffuf -w entradas.txt -u https://ejemplo.com/ -X POST -H "Content-Type: application/json" \
  -d '{"name": "FUZZ", "key": "value"}' -fr "error"

# Fuzzing con múltiples wordlists
ffuf -w params.txt:PARAM -w values.txt:VAL -u https://ejemplo.com/?PARAM=VAL -mr "VAL" -c
```
