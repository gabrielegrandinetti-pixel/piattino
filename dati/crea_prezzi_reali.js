// Crea l'archivio dei prezzi reali per Piattino dai file scaricati da Open Prices
// e lo inserisce in index.html (tra /*OPDATA*/ e /*FINE*/). Usa la stessa logica dell'app.
// Uso: node crea_prezzi_reali.js <cartella con locs.json e loc*.json> <index.html>
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const [dir,html]=process.argv.slice(2);
(async()=>{
  const locs=JSON.parse(fs.readFileSync(path.join(dir,'locs.json')));
  const data=locs.map(l=>{const f=path.join(dir,'loc'+l.id+'.json');return{l,items:fs.existsSync(f)?JSON.parse(fs.readFileSync(f)):[]}});
  const b=await chromium.launch(),pg=await b.newPage();
  await pg.goto('file://'+path.resolve(html));await pg.waitForFunction(()=>window.PiattinoOP);
  const st=await pg.evaluate(data=>{const loc={};for(const{l,items}of data){const o=items.map(x=>window.PiattinoOP.obs(x,l)).filter(Boolean);loc[l.id]={n:l.price_count,o}}
    const d=new Date();const asof=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
    const st={ts:Date.now(),asof,loc};const a=window.PiattinoOP.agg(st);return{st,n:a.n,nat:Object.keys(a.nat).length,sm:Object.fromEntries(Object.entries(a.sm).map(([c,v])=>[c,Object.keys(v).length]))}},data);
  await b.close();
  for(const k of Object.keys(st.st.loc))if(!st.st.loc[k].o.length)st.st.loc[k].o=[];
  let s=fs.readFileSync(html,'utf8');const a=s.indexOf('/*OPDATA*/'),z=s.indexOf('/*FINE*/');
  s=s.slice(0,a)+'/*OPDATA*/'+JSON.stringify(st.st)+s.slice(z);fs.writeFileSync(html,s);
  console.log('osservazioni usate',st.n,'prodotti con media nazionale',st.nat,'per catena',st.sm);
})();
