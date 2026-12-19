### BASH PATH

export PATH=/ruta/que/quiero/agregar:$PATH

lo puedes poner directo en la terminal, pero creo eso soslo funciona para esa terminal

o debe de estar en el .bashrc / .zshrc

algo como esto

![[unknown.png]]
si ya está ahí, agrega tu ruta antes (después del = y antes de $HOME para ese ejemplo), seguida de un :

que quede algo como export PATH=/mi/nuev/ruta:$HOME/.local/bin:$PATH para ese mismo ejemplo (editado)

reinicias la terminal y ya te lo debería de tomar


