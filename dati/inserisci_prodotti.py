"""Inserisce l'archivio dei prodotti consigliati (da scarica_prodotti_off.py) in index.html.
Uso: python3 inserisci_prodotti.py prodotti.json index.html"""
import json,sys
d=open(sys.argv[1]).read();json.loads(d);p=sys.argv[2];s=open(p).read()
a=s.index('/*QDATA*/')+len('/*QDATA*/');z=s.index('/*FINEQ*/')
open(p,'w').write(s[:a]+d+s[z:]);print('inserito',len(d),'byte')
