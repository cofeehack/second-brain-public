# 📡 Bases de Datos de Vulnerabilidades

> 🔍 Fuentes actualizadas para consultar CVEs, zero-days, advisories y threat intelligence.

| # | Categoría | Fuente | Descripción | Uso |
|---|-----------|--------|-------------|-----|
| 1 | 🏛️ General | [NIST NVD](https://nvd.nist.gov/vuln/search) | Base de datos nacional de vulns de EE.UU. | Referencia oficial, CVSS v3/v4 |
| 2 | 🏛️ General | [MITRE CVE](https://cve.mitre.org/cve/search_cve_list.html) | Catálogo global de CVEs | ID único de cada vuln |
| 3 | 🏛️ General | [CVEDetails](https://www.cvedetails.com/) | Datos de vulns + exploits | Buscar por producto/versión |
| 4 | 🏛️ General | [VulDB](https://vuldb.com/) | Base de datos #1 de vulnerabilidades | Threat intelligence, feeds |
| 5 | 🏛️ General | [Vulners](https://vulners.com/) | Motor de búsqueda de inteligencia de seguridad | Buscador unificado |
| 6 | 📦 Open Source | [GitHub Advisory DB](https://github.com/advisories) | CVEs + avisos originados por GitHub | Dependencias de proyectos |
| 7 | 📦 Open Source | [OSV.dev](https://osv.dev/list) | Vulnerabilidades de código abierto | API, ecosistema OSS |
| 8 | 📦 Open Source | [Snyk](https://security.snyk.io/) | BD de vulns open source | npm, pip, maven, etc. |
| 9 | 📦 Open Source | [Mend](https://www.mend.io/vulnerability-database/) | La mayor BD de vulns open source | Escaneo de dependencias |
| 10 | ☁️ Cloud | [CloudVulnDB](https://www.cloudvulndb.org/) | Vuln. en la nube (abierta) | AWS, Azure, GCP |
| 11 | ☁️ Cloud | [Aqua Security](https://avd.aquasec.com/) | Vulns en infraestructura cloud native | Containers, K8s |
| 12 | 🏭 Vendor | [Red Hat Security](https://access.redhat.com/security/security-updates/) | Avisos de seguridad Red Hat | RHSA, parches RHEL |
| 13 | 🏭 Vendor | [Cisco PSIRT](https://sec.cloudapps.cisco.com/security/center/publicationListing.x) | Avisos de seguridad Cisco | Equipos de red, IOS |
| 14 | 🏭 Vendor | [Microsoft MSRC](https://msrc.microsoft.com/update-guide/en-us) | Centro de respuesta Microsoft | Patch Tuesday, CVEs MS |
| 15 | 🔴 Zero-Day | [Trend Micro ZDI](https://www.zerodayinitiative.com/advisories/published/) | Zero Day Initiative | Zero-days pagados |
| 16 | 🔴 Zero-Day | [Google Project Zero](https://bugs.chromium.org/p/project-zero/issues/list?can=1&q=&sort=-id&colspec=ID%20Type%20Status%20Priority%20Milestone%20Owner%20Summary) | Zero-days descubiertos por GPZ | 90-day disclosure |
| 17 | 🔴 Zero-Day | [InTheWild.io](https://inthewild.io/feed) | Feed de CVEs explotados activamente | Saber qué se usa en ataques reales |
| 18 | 🔔 Alertas | [OpenCVE.io](https://www.opencve.io/cve) | Alertas personalizadas de nuevos CVEs | Notificaciones por email |
| 19 | 🔔 Alertas | [ScanFactory](https://in.scanfactory.io/cvemon.html) | Monitorización de seguridad en tiempo real | RSS/feeds de CVE |
| 20 | 🔬 Exploits | [Rapid7 DB](https://www.rapid7.com/db/) | Base de datos de vulns y exploits | Metasploit modules |
| 21 | 🔬 Exploits | [Vulmon](https://vulmon.com/) | Motor de búsqueda de exploits | Encontrar PoCs |
| 22 | 🔬 Exploits | [Vulnerability Lab](https://www.vulnerability-lab.com/) | Investigación, bug bounty | Writeups detallados |
| 23 | 🔬 Exploits | [Trickest CVE Repo](https://github.com/trickest/cve) | Repo masivo de CVEs con PoCs | Automatización |
| 24 | 🌐 OSINT | [SynapsInt](https://synapsint.com/) | Herramienta unificada de investigación OSINT | Recon completa |
| 25 | 🌐 OSINT | [CNVD (China)](https://www.cnvd.org.cn/) | Base de Datos Nacional de Vulns de China | Vulns de productos chinos |
| 26 | 🌐 OSINT | [VulnIQ](https://vulniq.com/) | Inteligencia y gestión de vulns | Correlación de datos |
| 27 | 🤖 IoT | [VARIoT](https://www.variotdbs.pl/vulns/) | Base de datos de vulnerabilidades IoT | Dispositivos conectados, firmware |

---

## 🔥 ¿Cómo monitorear CVEs críticos?

### Opción 1: OpenCVE.io (recomendada)
Regístrate, configura alertas por producto, recibís email por CVE nuevo.

### Opción 2: Decime _"chequeame CVEs críticos".  
*. jecuto `Scripts/cve-monitor.sh` al instante y te resumo los resultados acá.*

También podés preguntar por productos específicos: _"hay CVEs críticos de nginx?"_