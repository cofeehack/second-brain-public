




***Sirve***
~~~bash
ffuf -u http://172.17.0.2:2300/FUZZ -w /Users/macbookpro/wordlists/SecLists/Discovery/Web-Content/DirBuster-2007_directory-list-2.3-medium.txt -e .php,.txt,.py,.bak,.sql -fs 806 -v -s

products
static
assets
~~~


### Explicación de los parámetros según tu manual:

- **`-u`**: Define la URL objetivo; la palabra clave `FUZZ` será reemplazada por las entradas del diccionario.
    
- **`-w`**: Especifica la ruta de la lista de palabras. Al usar `~`, la terminal traduce automáticamente `/Users/macbookpro/`.
    
- **`-e`**: Extiende la palabra clave `FUZZ` con una lista de extensiones separadas por comas.
    
- **`-fs`**: Filtra las respuestas basándose en el tamaño del cuerpo (en este caso, 806 bytes).
    
- **`-c`**: Activa la salida con colores para mejorar la legibilidad.


*ACtualizar*
~~~
ffuf -V
ffuf version: 2.1.0-dev
go install github.com/ffuf/ffuf/v2@latest
