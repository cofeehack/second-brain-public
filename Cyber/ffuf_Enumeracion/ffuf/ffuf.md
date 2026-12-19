Es una herramienta extremadamente rápida y flexible para **fuzzing** de directorios, subdominios, parámetros HTTP y más. Se basa en la ejecución de ataques de fuerza bruta contra aplicaciones web con el objetivo de descubrir **archivos ocultos, directorios, API endpoints, subdominios** o vulnerabilidades de inyección.

| Flag  | Función                                                                                      |
| ----- | -------------------------------------------------------------------------------------------- |
| `-ac` | Auto Calibration. Detecta y filtra automáticamente respuestas repetitivas (muy recomendado). |
| `-mc` | Match HTTP Status Codes (include).                                                           |
| `-fc` | Filter HTTP Status Codes (exclude).                                                          |
| `-ms` | Match por tamaño de respuesta.                                                               |
| `-fs` | Filtrar por tamaño de respuesta.                                                             |
| `-mw` | Match por número de palabras.                                                                |
| `-fw` | Filtrar por número de palabras.                                                              |
| `-ml` | Match por número de líneas.                                                                  |
| `-fl` | Filtrar por número de líneas.                                                                |
| `-mt` | Match por tiempo de respuesta (TTFB).                                                        |

---
*Descubrimiento de directorios ocultos*

```shell
ffuf -u https://example.com/FUZZ -w wordlist.txt
```


_Usa `wordlist.txt` para encontrar directorios en el sitio web._

### Escaneo de subdominios

```shell
ffuf -u https://FUZZ.example.com -w subdomains.txt -H "Host: abs.thehackerslabs"
```

_Utiliza una lista de subdominios para encontrar activos adicionales._

### Fuzzing de parámetros en una URL

```shell
ffuf -u "https://labs.thehackerslabs.com=test" -w params.txt
```

_Prueba diferentes parámetros en la URL para identificar puntos de inyección._

### Búsqueda de archivos con extensiones específicas

```shell
ffuf -u https://example.com/FUZZ -w wordlist.txt -e .php,.html,.js
```

_Explora archivos con extensiones `.php`, `.html` y `.js`._

### Guardar resultados en formato JSON

```shell
ffuf -u https://example.com/FUZZ -w wordlist.txt -o resultados.json -of json
```

_Guarda la salida en un archivo JSON para análisis posterior._

## Consejos para optimizar resultados

- **Usar diccionarios adecuados**: Para directorios, subdominios o parámetros.
- **Ajustar el número de hilos (`-t`)**: Evita ser bloqueado por WAFs.
- **Utilizar cabeceras personalizadas (`-H`)**: Para evadir restricciones.
- **Filtrar respuestas (`-fc 403,404`)**: Evita ruido en los resultados.