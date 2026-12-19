
~~~
ffuf -u https://buscadoresflamencos.com/FUZZ -w /Users/macbookpro/wordlists/SecLists/Discovery/Web-Content/DirBuster-2007_directory-list-2.3-medium.txt -e php,txt,py,bak,sql -fs 806 -v -s
~~~


```
ffuf -u https://buscadoresflamencos.com/FUZZ -w ~/wordlists/SecLists/Discovery/Web-Content/DirBuster-2007_directory-list-2.3-medium.txt -e .php,.txt,.py,.bak,.sql -fs 806 -mc 200 -c -v -s
```


~~~bash
ffuf -u https://buscadoresflamencos.com/FUZZ -w ~/wordlists/3SecLists/Discovery/Web-Content/DirBuster-2007_directory-list-2.3-medium.txt -e .php,.txt,.py,.bak,.sql -fs 806 -mc 200 -c -v -s
~~~

### Explicación de los parámetros según tu manual:

- **`-u`**: Define la URL objetivo; la palabra clave `FUZZ` será reemplazada por las entradas del diccionario.
    
- **`-w`**: Especifica la ruta de la lista de palabras. Al usar `~`, la terminal traduce automáticamente `/Users/macbookpro/`.
    
- **`-e`**: Extiende la palabra clave `FUZZ` con una lista de extensiones separadas por comas.
    
- **`-fs`**: Filtra las respuestas basándose en el tamaño del cuerpo (en este caso, 806 bytes).
    
- **`-c`**: Activa la salida con colores para mejorar la legibilidad.

1. Descubrimiento de directorios/archivos

~~~bash
ffuf -u 'https://e934cf30070d0acd.challenges.thehackerslabs.com/FUZZ' \
     -w ~/wordlists/SecLists/Discovery/Web-Content/DirBuster-2007_directory-list-2.3-medium.txt \
     -e .php,.txt,.html,.bak,.old,.xml,.json,.env \
     -fc 401 \
     -c3
~~~

___

~~~bash 
ffuf -c \
-w /Users/macbookpro/wordlists/SecLists/Discovery/Web-Content/DirBuster-2007_directory-list-2.3-medium.txt \
-u http://154.57.164.77:31568/recursive_fuzz/level1/level2/level3/FUZZ \
-e .html -recursion -recursion-depth 2 -rate 500
~~~

