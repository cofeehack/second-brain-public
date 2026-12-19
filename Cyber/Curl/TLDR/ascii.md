> [!info] 💻 ASCII Cheat Sheet (EN 🇺🇸 | ES 🇪🇸)

| Command              | English                                                                           | Español                                                                                |
| -------------------- | --------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| `brew install ascii` | Install the ASCII utility.                                                        | Instala la utilidad **ascii**.                                                         |
| `ascii`              | Show the complete ASCII table.                                                    | Muestra la tabla ASCII completa.                                                       |
| `ascii A`            | Display all representations of the character **A** (Decimal, Hex, Octal, Binary). | Muestra todas las representaciones del carácter **A** (Decimal, Hex, Octal y Binario). |
| `ascii -t A`         | Short, script-friendly output.                                                    | Salida corta ideal para scripts.                                                       |
| `ascii -s HTB`       | Show ASCII values for each character in the string.                               | Muestra el valor ASCII de cada carácter de la cadena.                                  |
| `ascii -d`           | Display the ASCII table in decimal.                                               | Muestra la tabla ASCII en decimal.                                                     |
| `ascii -x`           | Display the ASCII table in hexadecimal.                                           | Muestra la tabla ASCII en hexadecimal.                                                 |
| `ascii -o`           | Display the ASCII table in octal.                                                 | Muestra la tabla ASCII en octal.                                                       |
| `ascii -b`           | Display the ASCII table in binary.                                                | Muestra la tabla ASCII en binario.                                                     |

### 🎯 Common ASCII Values

| Char | Dec | Hex | Bin | Common Use |
|:---:|:---:|:---:|:---:|------------|
| `A` | 65 | `0x41` | `01000001` | Text encoding |
| `a` | 97 | `0x61` | `01100001` | Payloads |
| `0` | 48 | `0x30` | `00110000` | Numbers |
| `/` | 47 | `0x2F` | `00101111` | URLs, Paths |
| `:` | 58 | `0x3A` | `00111010` | URLs |
| `<` | 60 | `0x3C` | `00111100` | HTML / XSS |
| `>` | 62 | `0x3E` | `00111110` | HTML / XSS |
| `"` | 34 | `0x22` | `00100010` | JSON / HTML |
| `'` | 39 | `0x27` | `00100111` | SQL Injection |

---

### 🔥 Why is ASCII important?

| English | Español |
|----------|----------|
| Decode payloads | Decodificar payloads |
| Analyze HTTP requests | Analizar peticiones HTTP |
| Understand URL Encoding | Comprender URL Encoding |
| Reverse Engineering | Ingeniería inversa |
| Buffer Overflow | Desbordamientos de búfer |
| Shellcode Analysis | Análisis de shellcode |
| Malware Analysis | Análisis de malware |
| Web Security (XSS, SQLi) | Seguridad Web (XSS, SQLi) |

---

### ⚡ Quick Commands

```bash
ascii
ascii A
ascii -t A
ascii -s HTB
ascii -d
ascii -x
ascii -o
ascii -b
```
