# Nitidezza (sharpen)

Il modulo **nitidezza** (*sharpen*) aumenta la nitidezza dei dettagli con una maschera di contrasto standard (UnSharp Mask, USM). Funziona incrementando il contrasto attorno ai bordi e quindi l'impressione di nitidezza; è applicato al canale L dello spazio Lab.[^manuale-sharpen]

!!! warning "Modulo non più raccomandato"
    Il manuale indica che l'algoritmo USM esegue sfocature in Lab, con possibili effetti indesiderati, e non è più raccomandato. Per ridurre lo sfocato suggerisce i preset del modulo **contrast equalizer** (*deblurring*), per la nitidezza generale il modulo **local contrast**.[^manuale-sharpen]

## Scheda tecnica

| | |
|---|---|
| **Descrizione** | aumenta la nitidezza dei dettagli con una UnSharp Mask standard |
| **Scopo** | correttivo |
| **Ingresso** | lineare o non lineare, Lab, display-referred o scene-referred |
| **Elaborazione** | frequenziale, Lab |
| **Uscita** | quasi lineare, Lab, display-referred o scene-referred |

Fonte: `description()` nel sorgente e manuale 5.6.[^src-sharpen][^manuale-sharpen]

## Quando usarlo nel flusso scene-referred

Nel flusso moderno questo modulo non è la scelta primaria. Le alternative indicate dal manuale per questo modulo sono i preset di deblurring del **contrast equalizer** e il modulo **local contrast** per la nitidezza generale.[^manuale-sharpen] Il modulo **diffuse or sharpen** ([pagina dedicata](diffuse-sharpen.md)) opera in RGB lineare ed è la via più recente per recuperare nitidezza; il manuale, nella sezione di *sharpen*, non lo nomina esplicitamente.

## Parametri

Intervalli e default sono quelli del sorgente 5.6.2.[^src-sharpen]

| Parametro | Intervallo | Default | Descrizione |
|-----------|------------|---------|-------------|
| **radius** | da 0 a 99 (cursore morbido fino a 8) | 2,0 | Raggio della sfocatura gaussiana usata dall'algoritmo, che definisce l'estensione spaziale del miglioramento dei bordi. Valori molto alti portano a sovra-nitidezza evidente.[^src-sharpen][^manuale-sharpen] |
| **amount** | da 0 a 2 | 0,5 | Intensità della nitidezza.[^src-sharpen][^manuale-sharpen] |
| **threshold** | da 0 a 100 | 0,5 | Le differenze di contrasto inferiori alla soglia sono escluse dalla nitidezza: serve a evitare di amplificare il rumore.[^src-sharpen][^manuale-sharpen] |

I cursori mostrano tre cifre decimali e non usano fattori di conversione o unità: i valori visualizzati coincidono con quelli del sorgente.[^src-sharpen]

## Note d'uso

- **Preset**: il sorgente definisce un preset «sharpen» con i valori predefiniti (radius 2,0, amount 0,5, threshold 0,5), limitato alle immagini raw.[^src-sharpen]
- **Rumore**: se la nitidezza amplifica il rumore, aumenta *threshold* oppure applica prima la riduzione del rumore.[^manuale-sharpen]
- **Raggio**: la sfocatura interna è limitata nel sorgente a una dimensione massima in pixel, quindi un radius molto alto non produce un effetto proporzionalmente più ampio.[^src-sharpen]
- **Maschere**: il modulo supporta la fusione con maschere (blending), utile per limitare l'effetto a regioni dell'immagine.[^src-sharpen]

## Fonti

[^manuale-sharpen]: Manuale utente darktable 5.6, sezione *sharpen* (processing modules): https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/sharpen/
[^src-sharpen]: Sorgente darktable 5.6.2, `src/iop/sharpen.c` (tag `release-5.6.2`): https://github.com/darktable-org/darktable/blob/release-5.6.2/src/iop/sharpen.c
