

*Revisar los logs*
![[Pasted image 20260615224509.png|600]]

*Este comando es nativo de mac.*    ***Revisar los logs****

```
journalctl --user -u llama-server.service -f

`journalctl` es la herramienta de línea de comandos estándar en sistemas Linux modernos (que utilizan `systemd`) para **ver, filtrar y gestionar los registros (logs) del sistema**.
```

*Para reemplazaRLO PODEMOS USAR*

```
log stream --predicate 'process == "ollama"'
```
___
*Este comando muestra en tiempo real todo lo que hace el proceso de Ollama (incluyendo cuando carga Mistral NeMo, procesa tokens, etc.).*
```
log stream --predicate 'process == "ollama"' --level debug
```
___

cat ~/.ollama/logs/server.log
___





### Factores clave para entender este consumo:

1. **La Regla del "Cuantizado":** En una cuantización de 4 bits, un modelo ocupa aproximadamente **0.7 a 0.8 GB por cada 1 billón (B) de parámetros**. Como el formato `IQ4_XS` es un formato de alta eficiencia, está ligeramente por encima de los 4 bits, por lo que redondeamos al alza para seguridad.
    
2. **VRAM vs. RAM:** Estos números son lo que el modelo ocupa "en reposo" al cargarse. Para generar texto (contexto, KV Cache), necesitas añadir **2-4 GB extra de VRAM**.

3. **¿Tienes suficiente?**
    - Si tienes una tarjeta de **24 GB de VRAM** (como una RTX 3090 o 4090), ambos modelos correrán cómodamente.
    - Si tienes **16 GB de VRAM**, el modelo de 35B tendrá que hacer "offloading" a la RAM del sistema (lo que hará que la respuesta sea extremadamente lenta) o no cargará.
        

### Recomendaciones técnicas para optimizar tu M5
- **Cuantización:** Para aprovechar al máximo tus 48 GB, busca siempre versiones **Q4_K_M** o **Q5_K_M** del modelo. Ofrecen el mejor equilibrio entre precisión (inteligencia) y uso de memoria.




![[Captura de pantalla 2026-06-21 a la(s) 12.42.59 a.m..png]]