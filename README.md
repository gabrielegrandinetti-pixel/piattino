# Piattino

Spesa settimanale automatica per la famiglia: imposti budget, persone, allergie e pasti,
e Piattino prepara il menu (primo + secondo, dolce se vuoi) e la lista della spesa
con i prezzi del tuo supermercato.

**Apri l'app:** https://gabrielegrandinetti-pixel.github.io/piattino/

## Come si aggiorna

- `index.html` è tutta l'app. Ogni modifica su `main` viene pubblicata su GitHub Pages
  (workflow *Pubblica*).
- Ogni lunedì il workflow *Aggiorna dati* scarica i prezzi reali da Open Prices e i
  prodotti consigliati da Open Food Facts, li inserisce in `index.html` e ripubblica.
- L'app Android scarica da sola l'ultima versione pubblicata e la tiene per l'uso offline.

## Script dei dati (`dati/`)

| Script | Cosa fa |
|---|---|
| `scarica_open_prices.py <cartella>` | scarica punti vendita e prezzi italiani da Open Prices |
| `crea_prezzi_reali.js <cartella> index.html` | li converte nel formato dell'app e li inserisce |
| `estrai_mappa.js index.html mappa.json` | estrae la mappa ingredienti → categorie |
| `scarica_prodotti_off.py mappa.json prodotti.json` | cerca i prodotti su Open Food Facts e calcola il punteggio Piattino |
| `inserisci_prodotti.py prodotti.json index.html` | inserisce i prodotti consigliati |

## Fonti dei dati

- Prezzi reali: [Open Prices](https://prices.openfoodfacts.org), licenza
  [ODbL](https://opendatacommons.org/licenses/odbl/1-0/).
- Prodotti e valori nutrizionali: [Open Food Facts](https://world.openfoodfacts.org),
  licenza ODbL.

Il punteggio Piattino è un'indicazione, non un consiglio medico.
