

| Flag | Función |
|------|----------|
| `-s` | Include Status Codes |
| `-C` | Exclude Status Codes |
| `-S` | Filter Size |
| `-W` | Filter Words |
| `-N` | Filter Lines |
| `-X` | Filter Regex |
| `-x` | Buscar extensiones (`php,txt,bak,js...`) |
| `-n` | Desactivar recursión |
| `--dont-scan` | Excluir rutas completas |
| `--filter-similar-to` | Filtrar respuestas similares a otra página |

```bash
feroxbuster \
--url http://example.com \
-w wordlist.txt \
-s 200 \
-S 10240 \
-X "error"
```
