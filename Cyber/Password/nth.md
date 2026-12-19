

(abreviatura de **Name-That-Hash**) es una herramienta de línea de comandos moderna y mantenida, diseñada para identificar automáticamente qué algoritmo se utilizó para generar un hash específico.

Aquí tienes un resumen de sus características clave:
- **Propósito:** Analiza un hash proporcionado y determina su posible tipo (por ejemplo, MD5, SHA256, bcrypt, etc.) basándose en su estructura, longitud y conjunto de caracteres.
- **Facilidad de uso:** Es una alternativa superior a scripts antiguos y manuales, ya que no requiere configuración de entornos Python complejos ni permisos de ejecución manuales.
- **Versatilidad:** Permite identificar hashes individuales desde la terminal, procesar listas completas desde archivos de texto o trabajar en un modo interactivo donde la herramienta solicita el input.
- **Estado:** Es una herramienta recomendada por su precisión y por estar diseñada específicamente para ser instalada y actualizada fácilmente a través de gestores de paquetes como Homebrew en macOS.
# Herramienta: Name-That-Hash (nth)

**Descripción:** Utilidad CLI para identificar algoritmos de cifrado de hashes. Es el estándar actual frente a scripts obsoletos.

### Uso Rápido

- **Identificar un hash:** `nth -t 'tu_hash_aqui'`
    
- **Procesar archivo de texto:** `nth -f lista_hashes.txt`
    
- **Modo interactivo:** `nth`
    

### Consideraciones

- **Motor:** Identifica mediante análisis de longitud, formato y juego de caracteres.
    
- **Gestión:** Se mantiene actualizado vía `brew upgrade name-that-hash`.
    
- **Ventaja:** Alta precisión y soporte para múltiples tipos de hash modernos.
    

¿Hay algún otro comando o flujo de trabajo de seguridad que quieras documentar en tu Obsidian?