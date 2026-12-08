"""Descarga exclusivamente páginas públicas de la web del grupo."""
import json, urllib.request, pathlib
base='https://public-api.wordpress.com/wp/v2/sites/dersoling.wordpress.com/pages'
pages=[]
for i in range(1,101):
    url=f'{base}?per_page=100&page={i}&_fields=id,parent,link,title,content'
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Dersoling-index/1.0'}),timeout=90) as r:
        data=json.load(r)
        total=int(r.headers.get('X-WP-TotalPages','9999'))
    if not isinstance(data,list): raise RuntimeError('Respuesta inesperada')
    pages.extend(data)
    if len(data)<100 or i>=total: break
else: raise RuntimeError('Límite de paginación alcanzado')
required={8,53,169,201,224,282}
if not required.issubset({p['id'] for p in pages}): raise RuntimeError('Faltan raíces documentales: no se publica el índice')
ids=set(required)
while True:
    next_ids=ids|{p['id'] for p in pages if p['parent'] in ids}
    if next_ids==ids:break
    ids=next_ids
path=pathlib.Path('pages.json');path.write_text(json.dumps([p for p in pages if p['id'] in ids],ensure_ascii=False),encoding='utf-8')
print('Páginas públicas exportadas:',len(ids))
