

<https://www.hostinger.co/tutoriales/comando-dig-linux>  **Cómo usar el comando Dig en Linux**

**dig** es una herramienta para realizar consultas a los servidores DNS para solicitar información sobre direcciones de host, intercambiadores de correo, servidores de nombres e información relacionada. Dicha herramienta puede ser utilizada desde cualquier **Linux** ( Unix ) o desde los sistemas operativos Mac OS X

En su forma más simple, la sintaxis del comando Dig se verá así:

```
dig [servidor] [nombre] [tipo]
```

**\[servidor\] –** la dirección IP o el hostname del nombre del servidor a consultar.
**\[nombre\]** – el nombre del registro de recursos que se debe buscar.
**tipo\]** – el tipo de consulta solicitada por dig. Por ejemplo, puede ser un registro A, un registro MX, un registro SOA o cualquier otro tipo. De forma predeterminada, dig realiza una búsqueda de un registro A si no se especifica ningún argumento de tipo.

Ejemplo
```
dig @10.10.10.13 cronos.htb ns  -- name server --
dig @10.10.10.13 cronos.htb mx  -- servidores de correo --
dig @10.10.10.13 cronos.htb axfr
```

El parámetro “**axfr**” es quien permite la transferencia de zona de dicho DNS, ya que se usa para **sincronizar y actualizar** datos de la zona cuando se produjeron cambios. Si bien la transferencia puede hacerse vía “axfr”, también es posible hacerla de forma incremental, denominada entonces “[ixfr](https://tools.ietf.org/html/rfc1995)” -cuando se ejecuta la solicitud se obtiene la transferencia de toda la zona como respuesta. Sin la debida configuración, esto le permite a un atacante **replicar la base de datos DNS**, obteniendo información sensible.
