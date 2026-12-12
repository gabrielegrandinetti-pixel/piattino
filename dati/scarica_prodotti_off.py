"""Scarica da Open Food Facts (licenza ODbL) i prodotti venduti in Italia per ogni
ingrediente di Piattino e calcola il punteggio Piattino (Nutri-Score, NOVA, additivi).
Uso: python3 scarica_prodotti_off.py <mappa.json> <out.json>
mappa.json: {id: "categorie separate da spazio|regex sul nome"} (OPM dell'app)"""
import json,re,sys,time,html,urllib.request,urllib.parse
M=json.load(open(sys.argv[1]));out=sys.argv[2]
NO=re.compile(r'trifolat|soffiat|pancake|ripien|granular|wafer|cookie|crema|sottacet|chips|snack|proteic|protein|pronto|ricotta e spinaci|tortellin|raviol|arachid|panat|e tonno',re.I)
F='code,product_name_it,product_name,brands,quantity,nutriscore_grade,nova_group,additives_n,stores_tags,unique_scans_n'
def get(u):
    for t in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'piattino-research/0.1'}),timeout=90) as r:return json.load(r)
        except Exception as e:print('retry',t,e,flush=True);time.sleep(15)
def score(p):
    w=s=0
    ns={'a':100,'b':80,'c':55,'d':30,'e':10}.get(p.get('nutriscore_grade'))
    if ns is not None:w+=.6;s+=.6*ns
    nv={1:100,2:85,3:60,4:20}.get(p.get('nova_group'))
    if nv is not None:w+=.3;s+=.3*nv
    if p.get('additives_n') is not None and w:w+=.1;s+=.1*max(0,100-25*p['additives_n'])
    return round(s/w) if w>=.6 else None
res={}
for i,v in M.items():
    k=v.index('|');cats=[c for c in v[:k].split(' ') if c];rx=v[k+1:]
    if not cats or not rx:continue
    r=re.compile(rx,re.I)
    q=urllib.parse.urlencode({'categories_tags':'|'.join('en:'+c for c in cats),'countries_tags_en':'italy','fields':F,'sort_by':'unique_scans_n','page_size':100})
    d=get('https://world.openfoodfacts.org/api/v2/search?'+q);time.sleep(7)
    if not d:continue
    L=[]
    for p in d.get('products',[]):
        n=html.unescape(p.get('product_name_it') or '').strip()
        if not n or NO.search(n) or not r.search(n):continue
        if i!='bevanda' and re.search('bevanda',n,re.I):continue
        sc=score(p)
        if sc is None:continue
        L.append([p['code'],n[:60],(p.get('brands') or '').split(',')[0].strip()[:30],(p.get('quantity') or '')[:15],p.get('nutriscore_grade') or '',p.get('nova_group') or 0,p.get('additives_n') if p.get('additives_n') is not None else -1,sc,[t for t in (p.get('stores_tags') or [])][:12]])
        if len(L)>=30:break
    L.sort(key=lambda x:-x[7]);res[i]=L[:6]
    print(i,len(d.get('products',[])),'->',len(L),[x[1]+' '+str(x[7]) for x in L[:3]],flush=True)
json.dump({'fonte':'Open Food Facts, licenza ODbL','aggiornato':time.strftime('%Y-%m-%d'),'p':res},open(out,'w'),ensure_ascii=False,separators=(',',':'))
print('fatto',len(res))
