Descargaremos el netcat 

netcat windows download
https://eternallybored.org/misc/netcat/ 

~~~
unzip netcat-win32-1.12.zip -d netcat

cd netcat

rm nc.exe
mv nc64.exe nc.exe
_____________

===Segunda opcion===

locate nc.exe
cp /opt/SecLists/Web-Shells/FuzzDB/nc.exe .
python -m http.server 80
