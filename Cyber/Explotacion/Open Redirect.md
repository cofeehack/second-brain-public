
## Open Redirect

Vulnerabilidad que permite redirigir usuarios a sitios maliciosos mediante parámetros de URL.

---

Ocurre cuando la aplicación redirige a una URL controlada por el usuario sin validación: `/redirect?url=https://evil.com`. Impacto: phishing convincente (dominio legítimo en la URL), robo de tokens OAuth, bypass de filtros SSRF. Bypasses: `//evil.com`, `/\evil.com`, `https://legit.com@evil.com`. Se encadena con otras vulnerabilidades como SSRF y OAuth.