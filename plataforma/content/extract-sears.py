"""Extrae únicamente las tres figuras citadas del PDF de trabajo del usuario."""
from pathlib import Path
import subprocess
root=Path(__file__).resolve().parents[2]
pdf=root/'Fisica Universitaria – Sears – Zemansky – 12ava Edicion ( PDFDrive ).pdf'
out=root/'plataforma/dist/assets/figuras-sears'
out.mkdir(parents=True,exist_ok=True)
for name,page,x,y,w,h in [
 ('ley-cero-17-2',595,790,380,1040,450),
 ('escalas-17-7',599,280,530,510,330),
 ('equilibrio-14-5',482,1410,1530,480,800),
]:
 subprocess.run(['pdftoppm','-f',str(page),'-l',str(page),'-scale-to','2800','-x',str(x),'-y',str(y),'-W',str(w),'-H',str(h),'-png','-singlefile',str(pdf),str(out/name)],check=True)
