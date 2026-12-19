https://github.com/elementalsouls/Claude-BugHunter

Resumen del repo
Claude-BugHunter (elementalsouls) es un bundle de skills para Claude Code enfocado en bug bounty y red team externo. Trae 83 skills, 15 slash commands y patrones extraídos de 681 reportes públicos de HackerOne, organizados en 24 clases de vulnerabilidades + ataques a plataformas enterprise (M365, Okta, vCenter, VPNs, etc). Se activan automáticamente por tema (no hay que invocarlas por nombre). Licencia MIT (código) + CC BY 4.0 (contenido). 4.7k⭐.
Fuera de alcance (a propósito): Active Directory interno, C2, post-explotación/lateral movement, evasión AV/EDR, iOS/hardware/RF/ICS, exploit de binarios/kernel.
# Claude-BugHunter — Catálogo completo de skills

Fuente: https://github.com/elementalsouls/Claude-BugHunter
Doc: https://github.com/elementalsouls/Claude-BugHunter/blob/main/docs/skills.md
Tags: #bugbounty #redteam #claude-skills #pentesting

## Hunt — Clases de vulnerabilidades web (58)

| Skill | Reseña | Reportes H1 |
|---|---|---|
| `hunt-api-misconfig` | Mass assignment, prototype pollution, HTTP verb tampering en APIs | — |
| `hunt-aspnet` | ViewState deserialization, machineKey recovery, bypass de MAC, trace.axd/elmah.axd | 1 |
| `hunt-ato` | Taxonomía de 9 rutas distintas a Account Takeover, más cadenas combinadas | — |
| `hunt-auth-bypass` | Bypass de autenticación | 12 |
| `hunt-brute-force` | Rate limiting débil/ausente: login, OTP/2FA, reset token, credential stuffing, enumeración de usuarios | 0 |
| `hunt-business-logic` | Fallas de lógica de negocio | 12 |
| `hunt-cache-poison` | Envenenamiento de caché | 10 |
| `hunt-captcha-bypass` | 6 patrones de bypass de CAPTCHA (omisión, replay, etc.) | — |
| `hunt-cicd` | GitHub Actions injection, runner poisoning, OIDC abuse, Jenkins RCE (CVE-2024-23897) | 18 |
| `hunt-clickjacking` | Falta de X-Frame-Options/CSP frame-ancestors, UI redressing | — |
| `hunt-cloud-misconfig` | Misconfiguraciones de nube/infraestructura | — |
| `hunt-cors` | Reflejo de origin con credentials, null-origin, bypass de regex de subdominio | — |
| `hunt-csrf` | Cross-Site Request Forgery | 15 |
| `hunt-deserialization` | Gadget chains Java (ysoserial), PHP (phpggc), pickle Python, .NET, Ruby Marshal, Log4Shell | 22 |
| `hunt-dispatch` | Loader interno del orquestador `/hunt` (no es una skill de caza) | — |
| `hunt-dom` | DOM Clobbering, postMessage hijacking, Service Worker abuse, CSS injection | 17 |
| `hunt-exceptional-conditions` | Manejo deficiente de errores: inputs malformados, stack traces, fallos abiertos | — |
| `hunt-file-upload` | RCE vía webshell, XSS vía SVG/HTML, SSRF vía XXE en DOCX, path traversal | — |
| `hunt-fintech-graphql` | GraphQL fintech: mutaciones de dinero, IDOR de balances, abuso de precisión decimal | 0 |
| `hunt-forgot-password` | 5 patrones en recuperación de cuenta (enumeración, token expuesto, etc.) | — |
| `hunt-graphql` | Vulnerabilidades de GraphQL | 12 |
| `hunt-grpc` | Server reflection, falta de auth, gRPC en texto plano, proto leakage | 6 |
| `hunt-host-header` | Envenenamiento de reset de password, cache poisoning, SSRF vía routing | 16 |
| `hunt-html-injection` | Inyección de HTML sin sanitizar | — |
| `hunt-http-smuggling` | Request smuggling (CL.TE, TE.CL, H2.CL, H2.TE) | — |
| `hunt-idor` | Insecure Direct Object Reference | 26 |
| `hunt-jwt-crypto` | alg:none, confusión de clave RS256→HS256, forja de tokens | — |
| `hunt-k8s` | K8s/Docker: API anónima, kubelet exec, etcd unauth, dashboard, RBAC, docker.sock | 13 |
| `hunt-laravel` | Debug mode, Telescope/Horizon expuesto, Ignition RCE (CVE-2021-3129) | 14 |
| `hunt-ldap` | LDAP/XPath Injection, bypass de auth, enumeración AD | 0 |
| `hunt-lfi` | LFI/RFI/Path Traversal, log poisoning→RCE, PHP filter-chain RCE | 31 |
| `hunt-llm-ai` | Bugs de IA/LLM: prompt injection, exfiltración vía tool-use, ASCII smuggling | 0 |
| `hunt-mfa-bypass` | 7 patrones de bypass de MFA/2FA | — |
| `hunt-misc` | Varios — categoría general | 225 |
| `hunt-nextjs` | Server Actions RCE, bypass de Middleware, ISR cache poisoning, SSRF en Image Opt | 0 |
| `hunt-nodejs` | Prototype Pollution→RCE, trust proxy mal configurado, SSTI (EJS/Pug/Handlebars) | 24 |
| `hunt-nosqli` | MongoDB operator injection, CouchDB, Redis command injection | 14 |
| `hunt-ntlm-info` | Fuga de info NTLM/Negotiate en IIS/SharePoint/Exchange expuestos | 1 |
| `hunt-oauth` | Vulnerabilidades de OAuth | 19 |
| `hunt-open-redirect` | Open redirect, encadenado a robo de token OAuth, phishing | 28 |
| `hunt-race-condition` | Condiciones de carrera | 12 |
| `hunt-rag-vector` | Envenenamiento persistente de vector stores/embeddings en pipelines RAG | 0 |
| `hunt-rce` | Remote Code Execution | 67 |
| `hunt-saml` | Ataques SAML/SSO | — |
| `hunt-session` | Fijación de sesión, invalidación insuficiente, JWT-como-sesión sin exp | 18 |
| `hunt-shadow-api` | APIs sombra/no documentadas, versiones legacy, diffing de endpoints | 0 |
| `hunt-sharepoint` | SharePoint on-prem: SOAP bypass, cadena ToolShell (CVE-2025-53770) | 1 |
| `hunt-source-leak` | Source maps, Swagger/OpenAPI expuesto, .env/.git, secretos en webpack | 31 |
| `hunt-spa-api` | Descubre la API oculta de una SPA desde el bundle JS, prueba broken access control | 1 |
| `hunt-springboot` | Actuator endpoints, SpEL injection→RCE, H2 console, Spring4Shell (CVE-2022-22965) | 16 |
| `hunt-sqli` | SQL Injection | 12 |
| `hunt-ssrf` | Server-Side Request Forgery | 15 |
| `hunt-ssti` | Server-Side Template Injection (Jinja2, Twig, Freemarker, ERB, etc.) | — |
| `hunt-subdomain` | Subdomain takeover | 3 |
| `hunt-tls-network` | Falta de HSTS, cifrados débiles, certs vencidos, DNS zone transfer, dangling CNAME | — |
| `hunt-websocket` | Cross-Site WebSocket Hijacking, Origin validation débil, socket.io bypass | 11 |
| `hunt-xss` | Cross-Site Scripting | 174 |
| `hunt-xxe` | XML External Entity | 10 |

## Ataques a plataformas enterprise (10)

| Skill | Reseña | Reportes |
|---|---|---|
| `apk-redteam-pipeline` | Pipeline red-team Android: acquisition APK, jadx, grep de secretos/JWT, Frida runtime | 1 |
| `cloud-iam-deep` | Cadena de ataque IAM en AWS/Azure/GCP, enfocado en explotación externa | 6 |
| `enterprise-vpn-attack` | Matriz de ataque a VPN/SSL (Cisco, Fortinet, Citrix, Palo Alto, Pulse/Ivanti, SonicWall, F5) | 1 |
| `ios-redteam-pipeline` | Pipeline red-team iOS: IPA, class-dump/Hopper/Ghidra, Keychain, ATS | 0 |
| `m365-entra-attack` | Cadena de ataque M365/Entra ID actualizada a 2026 | 1 |
| `meme-coin-audit` | Auditoría de meme coins: rug pull, honeypot, Solana SPL, Token-2022 | — |
| `okta-attack` | Ataque a Okta como IdP: enumeración, MFA fatigue, SMS bypass, password spray | 8 |
| `supply-chain-attack-recon` | Recon de supply chain: namespace squatting, dependency confusion, SBOM mining | 12 |
| `vmware-vcenter-attack` | Matriz vCenter/vSphere con cadena de CVEs (2021-2023) de alto impacto | 10 |
| `web3-audit` | Auditoría de smart contracts: 10 clases de bugs DeFi, PoC con Foundry | — |

## Recon & OSINT (5)

| Skill | Reseña | Reportes |
|---|---|---|
| `offensive-osint` | Arsenal operativo de OSINT para recon autorizado | — |
| `osint-methodology` | Metodología integral de OSINT para red-team externo | — |
| `recon-scope-triage` | Triage de resultados ASM/recon para confirmar propiedad real vs ruido | 1 |
| `security-arsenal` | Payloads, bypass tables, wordlists, patrones gf, lista de bugs siempre rechazados | — |
| `web2-recon` | Pipeline de recon: subfinder, dnsx, httpx, katana, waybackurls, gau, ffuf, LinkFinder | — |

## Metodología y mindset (4)

| Skill | Reseña | Reportes |
|---|---|---|
| `bb-local-toolkit` | Igual que `bb-methodology` pero con resolución de rutas/herramientas locales | — |
| `bb-methodology` | Punto de partida de cualquier sesión de bug bounty; qué hacer al cambiar de target | — |
| `bug-bounty` | Workflow completo: recon, aprendizaje previo, vulnerabilidades, reporte | — |
| `redteam-mindset` | Disciplina de operador red-team vs mentalidad WAPT defensiva | 1 |

## Reporting & validación (6)

| Skill | Reseña | Reportes |
|---|---|---|
| `bugcrowd-reporting` | Tácticas específicas de Bugcrowd: búsqueda de categoría VRT, override de severidad | — |
| `evidence-hygiene` | Captura de evidencia y redacción de PoC: cookies, PII, black-bar discipline | — |
| `mid-engagement-ir-detection` | Detectar parches del SOC/actividad del atacante durante el engagement | 1 |
| `redteam-report-template` | Formato de entregable red-team cliente (Subject/Observations/Impact/PoC) | 1 |
| `report-writing` | Escritura de reportes H1/Bugcrowd/Intigriti/Immunefi, CVSS 3.1, tono humano | — |
| `triage-validation` | Validación previa al reporte: 7-Question Gate, CVSS, lista de siempre-rechazados | — |
Nota: el repo incluye un aviso importante — Anthropic tiene salvaguardas en tiempo real que pueden bloquear o degradar el modelo (Opus 5 → Opus 4.8) en solicitudes ofensivas, incluso autorizadas. Para trabajo legítimo recomiendan inscribirse en el Cyber Verification Program (CVP) de Anthropic.