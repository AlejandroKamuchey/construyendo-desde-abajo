"""Une láminas y página en el archivo que se publica, y opcionalmente una copia de prueba con el envoltorio del artifact.
Uso: python3 -I montar.py [carpeta de prueba]"""
import os, sys, shutil
aqui = os.path.dirname(os.path.abspath(__file__))
h = open(os.path.join(aqui, "construyendo-desde-abajo-src.html"), encoding="utf-8").read().replace("/*LAMINAS*/", open(os.path.join(aqui, "laminas.js"), encoding="utf-8").read())
open(os.path.join(aqui, "construyendo-desde-abajo.html"), "w", encoding="utf-8").write(h)
print("construyendo-desde-abajo.html", len(h) // 1024, "KB")
if len(sys.argv) > 1:
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    cab = '<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light;box-sizing:border-box}body{margin:0;padding:0;font:14px -apple-system,sans-serif;background:#fff;color:#000}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n'
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(cab + h + "\n</body></html>\n")
    c = os.path.join(aqui, "clips")
    if os.path.isdir(c):
        shutil.copytree(c, os.path.join(d, "clips"), dirs_exist_ok=True)
