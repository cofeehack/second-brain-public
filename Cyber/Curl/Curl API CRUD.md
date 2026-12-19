**Categoría:** Fundamentos HTTP

> [!tip]- Resumen
> Las APIs suelen mapear directamente sobre una base de datos: especificas la **tabla** y la **fila** en la URL (ej. `/api.php/city/london`), y el **método HTTP** define qué operación hacer sobre esa entidad. Estas 4 operaciones son el corazón de cualquier API CRUD/REST.
>
> - **Create** → `POST` (agrega datos nuevos)
> - **Read** → `GET` (lee datos existentes)
> - **Update** → `PUT` (reemplaza la entrada completa) — `PATCH` sería para actualización parcial
> - **Delete** → `DELETE` (borra la entrada)
>
> El control de acceso (qué usuario puede leer/escribir) depende de la cookie o header de autorización (JWT) que mandes — igual que vimos en la sección de POST. Sin autenticación adecuada, estas operaciones pueden ser una vulnerabilidad real (ej. cualquiera pudiendo editar/borrar datos ajenos).

## Read (GET)

**Buscar una ciudad específica:**

```bash
curl -s http://<SERVER_IP>:<PORT>/api.php/city/london | jq
```

**Buscar por coincidencia parcial:**

```bash
curl -s http://<SERVER_IP>:<PORT>/api.php/city/le | jq
```

**Traer todas las entradas (string vacío):**

```bash
curl -s http://<SERVER_IP>:<PORT>/api.php/city/ | jq
```

## Create (POST)

```bash
curl -X POST http://<SERVER_IP>:<PORT>/api.php/city/ -d '{"city_name":"HTB_City", "country_name":"HTB"}' -H 'Content-Type: application/json'
```

Verificar que se creó:

```bash
curl -s http://<SERVER_IP>:<PORT>/api.php/city/HTB_City | jq
```

## Update (PUT)

Se especifica la entrada a editar en la URL, y el nuevo contenido en el body:

```bash
curl -X PUT http://<SERVER_IP>:<PORT>/api.php/city/london -d '{"city_name":"New_HTB_City", "country_name":"HTB"}' -H 'Content-Type: application/json'
```

> [!bug]- Nota sobre PUT
> En algunas APIs, `PUT` también puede crear la entrada si no existe (upsert). En este ejemplo específico no fue el caso — probarlo con una ciudad inexistente es el ejercicio pendiente.

## Delete (DELETE)

```bash
curl -X DELETE http://<SERVER_IP>:<PORT>/api.php/city/New_HTB_City
```

Confirmar que se borró (debería devolver array vacío):

```bash
curl -s http://<SERVER_IP>:<PORT>/api.php/city/New_HTB_City | jq
```

> [!example]- PATCH vs PUT vs OPTIONS
>
> - `PATCH` → actualiza **parcialmente** una entrada (ej. solo `city_name`)
> - `PUT` → reemplaza la entrada **completa**
> - `OPTIONS` → sirve para consultar qué métodos acepta el servidor antes de elegir cuál usar

> [!bug]- Ejercicios pendientes
>
> - [ ] Agregar una ciudad nueva vía DevTools, reusando una request POST de la sección anterior
> - [ ] Intentar actualizar (`PUT`) una ciudad que no existe y ver el comportamiento
> - [ ] Borrar las ciudades creadas en los

vamos aprendiendo
