https://lmstudio.ai


*Para reemplazaRLO PODEMOS USAR*

```
log stream --predicate 'process == "ollama"'
```

~~~ls
ollama list
NAME                   ID              SIZE      MODIFIED
mistral-nemo:latest    e7e06d107c6c    7.1 GB    2 minutes ago
___________________-
ollama stop mistral-nemo
~~~
___
*Ver cuanta ram consuma*
~~~js
ollama ps
~~~
___
verlos en tiempo real mientras el modelo trabaja:
~~~js
tail -f ~/.ollama/logs/server.log
~~~

~~~js
cd ~/.lmstudio/models/
cd ~/.lmstudio/models/

~~~