```
gh repo clone kepano/obsidian-skills /private/tmp/kepano-obsidian-skills-install
```

Luego copié las carpetas `obsidian-bases`, `obsidian-cli`, `obsidian-markdown` y `json-canvas` a `~/.claude/skills/` y `~/.codex/skills/`.
~~~lua
~/.claude/skills/  (92)
├── Obsidian
│   ├── json-canvas                     # Archivos .canvas, mapas y diagramas — mantener
│   ├── obsidian-bases                # Bases, vistas, filtros y fórmulas — mantener
│   ├── obsidian-cli                       # Gestionar el vault desde la CLI — mantener
│   └── obsidian-markdown          # Markdown de Obsidian, wikilinks y callouts — mantener
│
├── OpenSpec
│   ├── openspec-apply-change           # Implementar cambios de OpenSpec — mantener si usas OpenSpec
│   ├── openspec-archive-change        # Archivar cambios completados — mantener si usas OpenSpec
│   ├── openspec-explore                     # Explorar y aclarar ideas — mantener si usas OpenSpec
│   ├── openspec-propose                    # Preparar una propuesta de cambio — mantener si usas OpenSpec
│   ├── openspec-sync-specs               # Sincronizar especificaciones — mantener si usas OpenSpec
│   └── openspec-update-change         # Revisar planes de OpenSpec — mantener si usas OpenSpec
│
├── Bug bounty, reconocimiento y reportes
│   ├── bb-local-toolkit                           # Herramientas locales para bug bounty — mantener si haces bug bounty
│   ├── bb-methodology                        # Método para iniciar y orientar una búsqueda — mantener
│   ├── bug-bounty                                # Flujo general de bug bounty — mantener
│   ├── bugcrowd-reporting                   # Formato y reglas de reportes para Bugcrowd — opcional si no usas Bugcrowd
│   ├── evidence-hygiene                      # Captura y limpieza de evidencia — mantener
│   ├── offensive-osint                           # OSINT para evaluaciones autorizadas — mantener si haces recon
│   ├── osint-methodology                   # Metodología de OSINT — mantener si haces recon
│   ├── recon-scope-triage                    # Comprobar alcance y propiedad de activos — mantener
│   ├── web2-recon                               # Reconocimiento de aplicaciones web — mantener
│   ├── report-writing                             # Redacción de reportes de seguridad — mantener
│   ├── redteam-report-template            # Estructura de entregables red team — mantener si haces red team
│   ├── triage-validation                         # Validar hallazgos antes de reportarlos — mantener
│   ├── redteam-mindset                        # Disciplina y enfoque de operaciones red team — mantener si haces red team
│   └── security-arsenal                          # Referencia de payloads y recursos de seguridad — mantener si haces seguridad
│
├── Familias hunt-*  (búsqueda de vulnerabilidades)
│   ├── hunt-api-misconfig             # Errores de configuración y control en APIs — mantener
│   ├── hunt-aspnet                       # Riesgos específicos de ASP.NET — opcional si no evalúas esa tecnología
│   ├── hunt-ato                             # Cadenas de toma de cuentas — mantener
│   ├── hunt-auth-bypass               # Saltos de autenticación — mantener
│   ├── hunt-brute-force               # Falta de límites de intentos y enumeración — mantener
│   ├── hunt-business-logic            # Fallos de lógica de negocio y precios — mantener
│   ├── hunt-cache-poison              # Cache poisoning y cache deception — mantener
│   ├── hunt-captcha-bypass            # Omisión o reutilización de CAPTCHA — mantener
│   ├── hunt-cicd                      # Riesgos de pipelines CI/CD — mantener si evalúas CI/CD
│   ├── hunt-clickjacking              # Engaño de interfaz mediante iframes — mantener
│   ├── hunt-cloud-misconfig           # Configuraciones inseguras de nube — mantener si evalúas cloud
│   ├── hunt-cors                      # Configuraciones CORS débiles — mantener
│   ├── hunt-csrf                      # Falsificación de solicitudes entre sitios — mantener
│   ├── hunt-deserialization           # Deserialización insegura — mantener
│   ├── hunt-dispatch                  # Elige habilidades hunt según la tecnología — mantener
│   ├── hunt-dom                       # Fallos DOM y mensajes entre ventanas — mantener
│   ├── hunt-exceptional-conditions    # Errores con entradas y condiciones inesperadas — mantener
│   ├── hunt-file-upload               # Vulnerabilidades de carga de archivos — mantener
│   ├── hunt-forgot-password           # Fallos de recuperación de cuentas — mantener
│   ├── hunt-graphql                   # Autorización y fallos en GraphQL — mantener si evalúas APIs
│   ├── hunt-grpc                      # Exposición y autorización en gRPC — opcional si no evalúas gRPC
│   ├── hunt-host-header               # Inyección de Host y envenenamiento de enlaces — mantener
│   ├── hunt-html-injection            # Inyección de HTML sin ejecución de JavaScript — mantener
│   ├── hunt-http-smuggling            # Request smuggling entre proxy y servidor — mantener
│   ├── hunt-idor                      # Acceso indebido a objetos ajenos — mantener
│   ├── hunt-jwt-crypto                # Fallos criptográficos y de firma JWT — mantener
│   ├── hunt-k8s                       # Exposición de Kubernetes y Docker — opcional si no evalúas contenedores
│   ├── hunt-laravel                   # Riesgos específicos de Laravel — opcional si no evalúas Laravel
│   ├── hunt-ldap                      # Inyección LDAP y XPath — mantener
│   ├── hunt-lfi                       # Inclusión de archivos y traversal de rutas — mantener
│   ├── hunt-llm-ai                    # Fallos en funciones de IA y prompt injection — mantener si evalúas IA
│   ├── hunt-mfa-bypass                # Omisión de MFA/2FA — mantener
│   ├── hunt-misc                      # Otras clases de vulnerabilidades — mantener
│   ├── hunt-nextjs                    # Riesgos específicos de Next.js — opcional si no evalúas Next.js
│   ├── hunt-nodejs                    # Riesgos específicos de Node.js — opcional si no evalúas Node.js
│   ├── hunt-nosqli                    # Inyección en bases NoSQL — mantener
│   ├── hunt-ntlm-info                 # Filtraciones de información NTLM — opcional si no evalúas esos servicios
│   ├── hunt-oauth                     # Fallos en OAuth — mantener
│   ├── hunt-open-redirect             # Redirecciones abiertas y cadenas de ataque — mantener
│   ├── hunt-race-condition            # Condiciones de carrera — mantener
│   ├── hunt-rag-vector                # Riesgos en RAG y bases vectoriales — opcional si no evalúas RAG
│   ├── hunt-rce                       # Ejecución remota de código — mantener
│   ├── hunt-saml                      # Fallos de SAML/SSO — mantener
│   ├── hunt-session                   # Gestión insegura de sesiones — mantener
│   ├── hunt-shadow-api                # APIs ocultas, antiguas o no documentadas — mantener
│   ├── hunt-sharepoint                # Riesgos de SharePoint Server — opcional si no evalúas SharePoint
│   ├── hunt-source-leak               # Filtración de código y artefactos — mantener
│   ├── hunt-spa-api                   # APIs expuestas por aplicaciones SPA — mantener
│   ├── hunt-springboot                # Riesgos específicos de Spring Boot — opcional si no evalúas Java/Spring
│   ├── hunt-sqli                      # Inyección SQL — mantener
│   ├── hunt-ssrf                      # Solicitudes del servidor hacia recursos indebidos — mantener
│   ├── hunt-ssti                      # Inyección en plantillas del servidor — mantener
│   ├── hunt-subdomain                 # Subdomain takeover — mantener
│   ├── hunt-tls-network               # TLS, certificados y DNS — mantener si haces recon
│   ├── hunt-websocket                 # Fallos en WebSocket — opcional si no evalúas apps en tiempo real
│   ├── hunt-xss                       # Cross-site scripting — mantener
│   └── hunt-xxe                       # XXE en XML y documentos — mantener
│
└── Red team, plataformas y áreas especializadas
    ├── apk-redteam-pipeline           # Evaluación de aplicaciones Android — opcional si no haces móvil
    ├── ios-redteam-pipeline           # Evaluación de aplicaciones iOS — opcional si no haces móvil
    ├── cloud-iam-deep                 # Cadenas de ataque IAM en AWS, Azure y GCP — opcional si no haces cloud
    ├── enterprise-vpn-attack          # Evaluación de VPN empresariales — opcional si no evalúas VPN
    ├── m365-entra-attack              # Evaluación de Microsoft 365 / Entra ID — opcional si no usas ese entorno
    ├── okta-attack                    # Evaluación de tenants Okta — opcional si no evalúas Okta
    ├── vmware-vcenter-attack          # Evaluación de VMware/vCenter — opcional si no evalúas VMware
    ├── supply-chain-attack-recon      # Recon de riesgos en cadenas de suministro — mantener si haces recon
    ├── mid-engagement-ir-detection    # Detectar cambios defensivos durante un ejercicio — mantener si haces red team
    ├── meme-coin-audit                # Auditoría de tokens meme — opcional si no haces cripto
    └── web3-audit                     # Auditoría de contratos inteligentes — opcional si no haces Web3
~~~

**Mi criterio:** conservaría Obsidian, OpenSpec si lo usas, y las habilidades generales de ciberseguridad, que encajan con tu vault de Cyber y certificaciones. Empezaría por revisar las marcadas **opcional** según las tecnologías que realmente evalúas. No eliminaría las `hunt-*` en bloque: son guías especializadas y solo se aplican a tareas relacionadas.

Sí, **se ve como un reguero**. Pero no conviene moverlas simplemente a carpetas como `Security/hunt-xss`: Claude Code espera las habilidades personales en `~/.claude/skills/<habilidad>/SKILL.md`, así que anidarlas podría hacer que no las detecte.

Para agruparlas de verdad, habría que empaquetarlas por categorías como _plugins_; Claude Code también admite habilidades dentro de plugins, aunque se invocan con nombres como `/plugin:habilidad`. [Documentación oficial de Claude Code](https://code.claude.com/docs/en/skills)

Yo las organizaría así, pero primero prepararía el empaquetado y verificaría que Claude siga encontrándolas antes de retirar las carpetas actuales.