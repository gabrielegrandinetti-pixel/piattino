import json,urllib.request,time,sys,os
out=sys.argv[1];os.makedirs(out,exist_ok=True)
def get(u):
    for t in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'piattino-research/0.1'}),timeout=170) as r:return json.load(r)
        except Exception as e:print('retry',t,u,e,flush=True);time.sleep(10)
    return None
locs=[];p=1
while True:
    d=get(f'https://prices.openfoodfacts.org/api/v1/locations?osm_address_country_code=IT&size=100&page={p}')
    if not d:break
    print('loc page',p,d.get('pages'),d.get('total'),flush=True)
    if d.get('total',0)>20000:print('filter not applied');sys.exit(1)
    locs+=d['items']
    if p>=(d.get('pages') or 1):break
    p+=1
locs=[l for l in locs if l.get('osm_address_country_code')=='IT' and (l.get('price_count') or 0)>0]
json.dump(locs,open(f'{out}/locs.json','w'));print('IT locations with prices',len(locs),sum(l['price_count'] for l in locs),flush=True)
for l in sorted(locs,key=lambda l:-l['price_count']):
    fn=f"{out}/loc{l['id']}.json"
    if os.path.exists(fn):continue
    items=[];p=1
    while True:
        d=get(f"https://prices.openfoodfacts.org/api/v1/prices?location_id={l['id']}&size=100&page={p}")
        if not d:break
        items+=d['items']
        if p>=(d.get('pages') or 1):break
        p+=1
    json.dump(items,open(fn,'w'));print('loc',l['id'],l.get('osm_brand') or l.get('osm_name'),len(items),flush=True)
print('done')
