
## Enumeración

Proceso de extraer información detallada de servicios, usuarios y recursos del objetivo.

---

Tras identificar servicios abiertos, la enumeración extrae información útil para encontrar vectores de ataque.

#### Por servicio

- **FTP (21)**: login anónimo, archivos accesibles — `ftp target`
- **SSH (22)**: banner grabbing, enumeración de usuarios — `ssh-audit`
- **SMB (445)**: shares, usuarios, políticas — `enum4linux -a target`, `crackmapexec smb target`
- **HTTP (80/443)**: fuzzing de directorios, vhosts, tecnologías — `gobuster`, `ffuf`
- **DNS (53)**: transferencias de zona, subdominios — `dig axfr @ns dominio`
- **LDAP (389)**: usuarios de dominio — `ldapsearch`
- **SNMP (161)**: información del sistema — `snmpwalk`

#### CMS (Gestores de contenido)

- **WordPress**: `wpscan --url URL -e u,vp,vt`
- **Joomla**: `joomscan`
- **Drupal**: `droopescan`