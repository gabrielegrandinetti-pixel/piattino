// Estrae dall'app la mappa ingredienti -> categorie Open Food Facts (OPM).
// Uso: node estrai_mappa.js <index.html> <mappa.json>
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const [html,out]=process.argv.slice(2);
(async()=>{const b=await chromium.launch(),pg=await b.newPage();await pg.goto('file://'+path.resolve(html));await pg.waitForFunction(()=>window.PiattinoOP);fs.writeFileSync(out,JSON.stringify(await pg.evaluate(()=>window.PiattinoOP.map)));await b.close()})();
