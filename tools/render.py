"""Render di prova. Uso: python tools/render.py out.png yaw pit zoom X Y Z [orto]
Millimetri. yaw=0: lato SINISTRO; yaw=pi: lato DESTRO; yaw=-pi/2: davanti. zoom = distanza in mm.
X,Y,Z = punto guardato (y 0 = piano del ferro, x negativo = davanti, z positivo = sinistra). orto=1: senza prospettiva."""
import os,sys
from playwright.sync_api import sync_playwright
P=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','index.html'))
out=sys.argv[1]; yaw,pit,zoom,X,Y,Z=map(float,sys.argv[2:8]); orto=len(sys.argv)>8 and sys.argv[8]=='1'
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    g=b.new_page(viewport={'width':1117,'height':919})
    g.goto('file://'+P); g.wait_for_timeout(1500)
    g.evaluate(f"yaw={yaw};pit={pit};zoom={zoom};T=[{X},{Y},{Z}];orto={'true' if orto else 'false'};dirty=true")
    g.wait_for_timeout(500); g.screenshot(path=out)
