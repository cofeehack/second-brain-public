https://github.com/cdmx-in/security-review


Este repositorio (`cdmx-in/security-review`) contiene una **Skill de auditoría de seguridad** para agentes de IA (como **Claude Code** o **Pi**).

Sirve para realizar **revisiones y análisis de seguridad automáticos** sobre tu código fuente antes de desplegarlo o hacer cambios importantes (_"Is this safe to ship?"_).

### ¿Qué hace exactamente?

1. **Escaneo de herramientas reales (SAST y SCA):** Ejecuta herramientas de análisis estático y escaneo de vulnerabilidades integradas como:
    
    - **Semgrep:** Para encontrar fallos de lógica y patrones vulnerables en el código.
        
    - **Gitleaks / TruffleHog:** Para detectar credenciales, tokens o API keys expuestas en el código o en todo el historial de Git.
        
    - **Trivy / OSV-Scanner:** Para verificar dependencias con vulnerabilidades conocidas (CVEs).
        
    - **Supabase / Firebase:** Revisión de políticas de seguridad a nivel de fila (RLS).
        
2. **Verificación y filtrado con IA:** No solo genera un listado de alertas de las herramientas; la IA lee los hallazgos y el código para **verificar si realmente son explotables**, eliminando falsos positivos.
    
3. **Reporte priorizado:** Genera un informe final clasificado por nivel de severidad (_High, Medium, Low_) con los pasos exactos para corregir cada vulnerabilidad.