# Ritocco (retouch)

Il modulo **retouch** è lo strumento centrale per la rimozione selettiva di elementi indesiderati (macchie, fili, sensor dust, riflessi) e per il ritocco avanzato della pelle, del cielo o di altre aree critiche. Estende il modulo deprecato *spot removal* (equivalente allo strumento *clone* di retouch), integrando clonazione, guarigione (*heal*), riempimento (*fill*) e sfocatura (*blur*) in un’unica interfaccia modulare, con supporto nativo alla **decomposizione wavelet** per un controllo multilivello dei dettagli[^darktable-usermanual-retouch][^pixls-wavelet].

!!! info "Retouch è il modulo di ritocco avanzato predefinito"
    *retouch* è il modulo per le operazioni di rimozione e correzione locale; il vecchio *spot removal* è deprecato e il suo equivalente è lo strumento *clone* di retouch[^darktable-usermanual-retouch].

## Panoramica

Retouch opera su due livelli concettuali distinti ma complementari:

1. **Rimozione geometrica**: tramite forme disegnate (*circle*, *ellipse*, *path*, *brush*) che definiscono l’area da modificare (*target*) e quella da cui attingere dati (*source*).  
2. **Elaborazione multilivello**: grazie alla decomposizione wavelet, permette di applicare gli stessi interventi su scale di dettaglio separate — dai livelli grossolani (a destra nella barra) alle texture fini della pelle (a sinistra) — senza alterare i dettagli non coinvolti[^darktable-usermanual-retouch][^pixls-wavelet].

A differenza di Lightroom’s Spot Removal o Photoshop’s Healing Brush, *retouch* non lavora su un singolo layer piatto: ogni livello wavelet è elaborato indipendentemente e poi ricomposto matematicamente, preservando la struttura reale dell’immagine[^pixls-wavelet]. Questo evita l’effetto “plastico” tipico dei metodi a sfocatura globale, come dimostrato nell’articolo PIXLS.US su *Mairi*, dove la pelle mantiene pori e rughe naturali anche dopo una marcata omogeneizzazione tonale[^pixls-wavelet].

## Flusso di lavoro consigliato

Il flusso ottimale per ritocchi professionali si articola in tre fasi sequenziali[^pixls-wavelet][^darktable-usermanual-retouch]:

<svg class="pipe" viewBox="0 0 900 146" role="img" aria-label="1. Esposizione + bilanciamento colore → 2. Decomposizione wavelet (retouch) → 3. Ritocco per scala (clone/heal sui livelli grossolani, blur sui livelli fini)"><defs><marker id="pa-retouch1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="126" rx="10"/><text class="pipe-t" x="144.0" y="67.4" text-anchor="middle">1. Esposizione +</text><text class="pipe-m" x="144.0" y="87.4" text-anchor="middle">bilanciamento colore</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="126" rx="10"/><text class="pipe-t" x="450.0" y="67.4" text-anchor="middle">2. Decomposizione</text><text class="pipe-m" x="450.0" y="87.4" text-anchor="middle">wavelet (retouch)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="126" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Ritocco per scala</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">(clone/heal sui livelli</text><text class="pipe-m" x="756.0" y="87.4" text-anchor="middle">grossolani,</text><text class="pipe-m" x="756.0" y="107.4" text-anchor="middle">blur sui livelli fini)</text><path class="pipe-arr" d="M278.0 73.0H314.0" marker-end="url(#pa-retouch1)"/><path class="pipe-arr" d="M584.0 73.0H620.0" marker-end="url(#pa-retouch1)"/></svg>

!!! tip "Quando usare la decomposizione wavelet"
    Di default non viene eseguita alcuna decomposizione wavelet (clone e heal funzionano anche senza). La decomposizione serve quando vuoi correggere un difetto su un solo livello di dettaglio, ad esempio macchie e imperfezioni della pelle su un livello grossolano lasciando intatta la texture fine (peli, capelli)[^darktable-usermanual-retouch].

### Passo 1: Configurazione wavelet

La prima azione pratica è impostare il numero di livelli wavelet:

- Clicca sul triangolo sotto la barra grafica *wavelet decompose* e trascinalo verso destra[^darktable-usermanual-retouch]  
- **Default**: `0` (nessuna decomposizione); trascinando il triangolo verso sinistra riduci i livelli[^darktable-usermanual-retouch]  

### Passo 2: Selezione della scala

Dopo aver impostato i livelli, seleziona quello da modificare:

- Clicca su uno dei quadrati grigi nella barra:  
  - **Quadrati a sinistra** = dettagli fini  
  - **Quadrati a destra** = dettagli grossolani; il quadrato bianco all'estrema destra è l'immagine residua[^darktable-usermanual-retouch]  
- Attiva *display wavelet scale* per mostrare il livello selezionato; compare il controllo *preview single scale*, che regola punti nero, bianco e grigio dell'anteprima (l'icona li imposta automaticamente) senza influire sull'elaborazione[^darktable-usermanual-retouch]

!!! warning "Non saltare la preview"
    Senza *preview single scale*, non puoi valutare se un livello contiene effettivamente il difetto da correggere (es. una macchia su livello 5 ma non su livello 2). Applicare *heal* su una scala sbagliata dà risultati poco naturali[^pixls-wavelet].

### Passo 3: Algoritmo e forma

Scegli l’algoritmo in base al tipo di difetto[^darktable-usermanual-retouch]:

| Algoritmo | Quando usarlo | Note |
|-----------|----------------|------|
| **Clone** | Nascondere una parte dell'immagine (*target*) copiandone un'altra (*source*), ad esempio una piccola nuvola nel cielo | Equivale al vecchio modulo *spot removal* |
| **Heal** | Come clone, ma quando i bordi della sorgente non combaciano con l'intorno | Colore e luma del campione vengono fusi per adattarsi meglio al contesto (basato sullo strumento heal di GIMP) |
| **Blur** | Appianare dettagli in una zona (ad esempio macchie grossolane della pelle su un livello wavelet) | Parametri: `blur type` e `blur radius` |
| **Fill** | Riempire la zona con un colore scelto quando non c'è un campione adatto | Parametri: `fill mode`, `fill color`, `brightness` |

## Parametri principali

| Parametro | Range | Default | Descrizione |
|-----------|--------|---------|-------------|
| **scales** | `0` – `15` | `0` | Numero di livelli di dettaglio in cui è decomposta l'immagine; zero = nessuna decomposizione[^darktable-usermanual-retouch]. |
| **current** | `0` – `scales` | `0` | Livello attualmente selezionato (segnato dal punto grigio chiaro nella barra)[^darktable-usermanual-retouch]. |
| **merge from** | `0` – `scales` | `0` | Applica una singola modifica a più livelli consecutivi, dal più grossolano fino al livello selezionato (ad esempio con *merge from* = 3 e scala massima 5, le modifiche fatte sul livello 5 valgono per i livelli 3, 4 e 5). `0` o la scala massima disabilitano il merge[^darktable-usermanual-retouch]. |
| **mask opacity** | `0.0` – `1.0` | `1.0` | Opacità della maschera della forma selezionata: 1.0 = effetto pieno, valori minori = fusione con l'immagine sottostante[^darktable-usermanual-retouch]. |
| **blur radius** | `0.1` – `200` px | `10` px | Raggio dello sfocatura per l’algoritmo *blur*[^darktable-usermanual-retouch]. |
| **blur type** | `gaussian`, `bilateral` | `gaussian` | Tipo di sfocatura applicata dall'algoritmo *blur*[^darktable-usermanual-retouch]. |
| **fill mode** | `erase`, `color` | `erase` | *erase* o riempimento con un colore scelto (*fill color*); *brightness* (−100% / +100%) regola la luminosità e funziona anche in modalità *erase*[^darktable-usermanual-retouch]. |

## Gestione source/target

Per garantire risultati naturali, la posizione di *source* e *target* deve essere controllata con precisione:

- **Source in “relative mode”**: `Shift + click` sul punto di origine → il simbolo `+` si fissa *relativamente* al cursore. Successivi *target* erediteranno lo stesso offset[^darktable-usermanual-retouch].  
- **Source in “absolute mode”**: `Ctrl + Shift + click` → il simbolo `+` si fissa in coordinate assolute, utile per copiare da una zona precisa (es. una porzione di cielo blu uniforme)[^darktable-usermanual-retouch].  
- **Posizionamento simultaneo**: per *circle*/*ellipse*, clicca e trascina dal *target* al *source* in un’unica azione[^darktable-usermanual-retouch].

!!! tip "Quando usare heal invece di clone"
    Se i bordi della forma sorgente non combaciano con l'intorno del *target* (ad esempio un campione di cielo leggermente più scuro che lascia un contorno visibile), passa da *clone* a *heal*: colore e luma vengono fusi con il contesto[^darktable-usermanual-retouch].

## Flusso di lavoro per la pelle (caso studio)

Basato sull’approccio *Mairi* di PIXLS.US[^pixls-wavelet]:

1. **Decomponi in più livelli** → seleziona un livello di dettaglio medio-grossolano  
2. **Applica *heal*** su macchie e discromie  
3. **Passa a un livello fine** (texture) → usa *blur* con `type = bilateral` per ammorbidire pori senza eliminare rughe  
4. **Usa *merge from*** per propagare il *blur* anche sui livelli più fini  
5. **Controlla con *preview single scale***: il livello grossolano mostra la correzione tonale, quello fine conferma che la texture è preservata[^pixls-wavelet]

## Walkthrough da video tutorial

### Esempio: Skin retouching with wavelet decomposition (Bruce Williams, darktable FR)
*Da [darktable ep 027 - The Retouch module](https://darktable.fr/posts/2019/01/darktable-ep-027-the-retouch-module/) (timestamp 8:12)*  
1. Imposta `scales` e attiva *display wavelet scale* con *preview single scale*  
2. Seleziona il livello più grosso e usa *heal* per rimuovere discromie tonali (valori di `mask opacity` a vista)  
3. Passa a un livello intermedio, imposta `blur type = bilateral` e un `blur radius` moderato, e applica su zone di transizione tra guance e fronte  
4. Attiva *merge from* e disegna una forma su un livello fine per uniformare pori senza toccare rughe  
5. Disattiva *preview single scale* e verifica il risultato su zoom 100%[^darktable-fr-2019-01]

### Esempio: Retouche beauté avec décomposition en ondelettes (JC Tutos, darktable FR)
*Da [Tuto N° 18 : Le module RETOUCHE . 2éme partie](https://darktable.fr/posts/2019/01/tuto-n-18-le-module-retouche-2eme-partie-decomposition-en-ondelettes-pour-la-retouche/) (timestamp 12:47)*  
1. Per ritoccare occhi rossi: seleziona un livello grossolano e usa *heal*, con *source* campionato dalla sclera vicina  
2. Per ridurre occhiaie: passa a un livello intermedio, usa *blur* e applica con una forma ellittica  
3. Per preservare ciglia: disattiva *merge from*, quindi applica *clone* su un livello fine con `mask opacity` ridotta  
4. Verifica con *display masks* attivo per assicurarsi che nessuna forma copra le ciglia[^darktable-fr-2019-01-tuto18-2]

### Esempio: Portrait skin smoothing workflow (PIXLS.US Mairi)
*Da [Skin Retouching with Wavelet Decompose](https://pixls.us/articles/skin-retouching-with-wavelet-decompose/) (fig. “Mairi Wavelet Decompose Smooth 5 by Pat David”)*  
1. Decomponi in più livelli e seleziona un livello grossolano  
2. Applica *blur* con `type = bilateral` su guance e fronte, regolando `radius` e `mask opacity` a vista  
3. Passa a un livello fine, usa *heal* con `mask opacity` ridotta per macchie isolate  
4. Su *current = 0* (immagine completa), applica *fill* con `brightness` leggermente positivo per uniformare la luminosità globale della pelle[^pixls-wavelet]

## Domande frequenti

### Problema: Maschera *heal* lascia un alone scuro intorno al target
Questo accade quando *source* e *target* hanno luminosità diversa. Soluzione: usare *relative mode* con `Shift+click`, quindi spostare il *source* in una zona con luminosità simile. In alternativa, usare *heal* al posto di *clone*, oppure lavorare su un livello grossolano della decomposizione wavelet[^darktable-usermanual-retouch].

### Problema: Effetto “plastico” persistente anche con wavelet
Spesso causato da un *blur radius* troppo grande applicato su un livello fine senza *merge from*. La soluzione è ridurre *blur radius* sui livelli fini, oppure usare *merge from* solo per interventi molto localizzati[^pixls-wavelet].

### Problema: Forme *path* non si chiudono correttamente su curve complesse
Le forme di retouch (*circle*, *ellipse*, *path*, *brush*) sono strumenti del modulo, separati dalla sua maschera. Per bordi stretti o curve complesse, valuta di usare *brush* invece di *path*; per forme *path* puoi aggiungere punti intermedi sul segmento[^darktable-usermanual-retouch].

## Consigli avanzati

- **Per il cielo**: usa *clone* (o *heal*) con *source* da una zona priva di nubi, a livello grossolano se lavori con la decomposizione wavelet; un *blur* leggero su un livello intermedio può fondere i bordi[^darktable-usermanual-retouch].  
- **Per i capelli**: per correggere macchie lavora su un livello grossolano, lasciando intatti i livelli fini dove ci sono i peli[^darktable-usermanual-retouch].  
- **Per le alte luci**: se un riflesso è presente solo su livelli grossolani, correggilo *solo lì*, senza propagarlo ai livelli più fini[^darktable-usermanual-retouch].  

!!! tip "Merge from"
    Impostare *merge from* a 0, o alla scala massima disponibile, disabilita il merge: ogni modifica vale solo per il livello in cui è stata definita[^darktable-usermanual-retouch].

## Preset built-in

Il modulo *retouch* non include preset integrati: le impostazioni ricorrenti si possono salvare come preset personali dal menu preset del modulo.

## Riferimenti visuali

![Interfaccia del modulo retouch (Ritocco) in darktable](../images/ui-retouch.png)
*Il modulo «retouch» (Ritocco) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- 📘 **Manuale ufficiale darktable – retouch**  
  [https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/retouch/](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/retouch/)  
- 📺 **Video tutorial: Skin Retouching with Wavelet Decompose (PIXLS.US)**  
  [https://pixls.us/articles/skin-retouching-with-wavelet-decompose/](https://pixls.us/articles/skin-retouching-with-wavelet-decompose/)  
- 📺 **Tutorial FR: Le module RETOUCHE – décomposition en ondelettes**  
  [https://darktable.fr/posts/2019/01/tuto-n-18-le-module-retouche-2eme-partie-decomposition-en-ondelettes-pour-la-retouche/](https://darktable.fr/posts/2019/01/tuto-n-18-le-module-retouche-2eme-partie-decomposition-en-ondelettes-pour-la-retouche/)  
- 📺 **Video tutorial ENG: The diffuse and sharpen module (A Dabble in Photography)**  
  [https://www.youtube.com/watch?v=jHlPh7gt3Y0](https://www.youtube.com/watch?v=jHlPh7gt3Y0)  

## Fonti

[^darktable-usermanual-retouch]: darktable user manual - retouch, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/retouch/#
[^pixls-wavelet]: PIXLS.US - Skin Retouching with Wavelet Decompose, https://pixls.us/articles/skin-retouching-with-wavelet-decompose/
[^darktable-fr-2019-01]: darktable.fr – Tuto N° 18 : Le module RETOUCHE . 2ème partie : DECOMPOSITION EN ONDELETTES, https://darktable.fr/posts/2019/01/tuto-n-18-le-module-retouche-2eme-partie-decomposition-en-ondelettes-pour-la-retouche/
[^darktable-fr-2019-01-tuto18-2]: darktable.fr – Tuto N° 18 : Le module RETOUCHE . 2ème partie (video timestamp 12:47), https://darktable.fr/posts/2019/01/tuto-n-18-le-module-retouche-2eme-partie-decomposition-en-ondelettes-pour-la-retouche/
