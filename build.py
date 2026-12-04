import json
t=open('plantilla.html',encoding='utf-8').read()
años=''.join('<option>%d</option>'%a for a in range(2026,1994,-1))
f=[('verde','Fondo verde','Fondo de pantalla verde: Proxy a todo color y el nombre de la banda'),
   ('oscuro','Fondo oscuro','Fondo de pantalla oscuro: Proxy a todo color y el nombre de la banda'),
   ('claro','Fondo claro','Fondo de pantalla claro: Proxy a todo color y el nombre de la banda'),
   ('color','Fondo color','Fondo de pantalla color: Proxy a todo color y el nombre de la banda'),
   ('arte','Arte del disco','Fondo de pantalla con el arte del disco')]
h=''
for k,n,alt in f:
    h+=('<div class="fondo"><img src="a/fondos/%s-16x9.webp" alt="%s" width="2560" height="1440" loading="lazy"><h2>%s</h2><div class="dl">'
        '<a href="a/fondos/%s-16x9.webp" download="jirafa-ardiendo-%s-16x9.webp">descargar 16:9</a>'
        '<a href="a/fondos/%s-16x10.webp" download="jirafa-ardiendo-%s-16x10.webp">descargar 16:10</a></div></div>')%(k,alt,n,k,k,k,k)
datos=open('a/avatares.json',encoding='utf-8').read().strip()
json.loads(datos)
assert '</script' not in datos
can=open('a/canciones.json',encoding='utf-8').read().strip()
json.loads(can)
assert '</script' not in can
out=t.replace('@@CANCIONES@@',can).replace('@@AÑOS@@',años).replace('@@FONDOS@@',h).replace('@@DATOS@@',datos)
open('index.html','w',encoding='utf-8').write(out)
print(len(out))
