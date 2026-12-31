"""Apre index.html con Chromium (WebGL software) e stampa gli errori di pagina. [] = nessun errore."""
import os
from playwright.sync_api import sync_playwright
P=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','index.html'))
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    g=b.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)+'\n'+str(x.stack))); g.on('console',lambda m:e.append(m.text) if m.type=='error' else None)
    g.goto('file://'+P); g.wait_for_timeout(1500); print(e)
