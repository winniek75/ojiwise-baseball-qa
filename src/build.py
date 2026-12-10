import sys, base64, io
sys.argv=['x','/mnt/user-data/uploads/ce0bd301-image.png','none']
import importlib.util
spec=importlib.util.spec_from_file_location('m','/home/claude/ojiwise/make.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
im=m.char(340); b=io.BytesIO(); im.save(b,'WEBP',quality=85); 
uri='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
s=open('app/index.src.html',encoding='utf-8').read().replace('__CHAR__',uri)
open('app/index.html','w',encoding='utf-8').write(s); print(len(s))
