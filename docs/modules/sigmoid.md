# Sigmoideo (sigmoid)

Il modulo **sigmoid** è un tone mapper basato su una curva log-logistica generalizzata, progettato per mappare la gamma dinamica *scene-referred* (illimitata) nel range limitato del display (0–100%), con metodi opzionali di preservazione del colore[^sigmoid-manual]. È uno dei tre moduli principali di compressione tonale in darktable — insieme a `filmic rgb` e `agx` — e rimane particolarmente apprezzato per la sua semplicità, prevedibilità e controllo fine sulle transizioni tonali, specialmente in ritratti e immagini con ampie zone di pelle o cielo uniforme[^filmic-sigmoid-p4][^sigmoid-fr].

!!! info "Sigmoid è un modulo *display transform*"
    Sigmoid opera nella fase *display-referred* della pipeline: tutti i moduli posti **prima** di sigmoid lavorano in spazio scene-referred (RGB lineare); tutti quelli **dopo** operano su dati già mappati al display. Di norma si abilita un solo tone mapper per immagine (sigmoid, `filmic rgb` o AgX)[^sigmoid-manual].

## Panoramica

Sigmoid applica una curva S modificata (sigmoidale) per comprimere i valori RGB, con due parametri fondamentali che ne definiscono il comportamento:

1. **Contrast**: regola la pendenza centrale della curva, lasciando invariato il grigio medio: valori più alti richiedono meno esposizione per raggiungere il bianco del display e rendono le ombre più scure.
2. **Skew**: sposta il baricentro della curva verso le luci (valori positivi) o le ombre (valori negativi), consentendo di trasferire contrasto da una zona all’altra *senza alterare il contrasto al grigio medio*[^sigmoid-manual][^filmic-sigmoid-p3].

In sigmoid la conservazione del colore avviene principalmente attraverso la scelta della modalità di elaborazione (`per channel` vs `rgb ratio`) e l’opzione `preserve hue`; in modalità `per channel` una sezione *primaries* permette inoltre di attenuare e ruotare le primarie prima della curva[^sigmoid-manual]. Questo lo rende più “puro” come strumento di mappatura tonale, ma richiede un’integrazione consapevole con moduli successivi come `color balance rgb` o `color calibration` per la gestione cromatica.

## Flusso di lavoro consigliato

Il flusso ottimale con sigmoid segue rigorosamente la gerarchia della pipeline scene-referred[^sigmoid-manual]:

<svg class="pipe" viewBox="0 0 900 146" role="img" aria-label="1. Esposizione → 2. Bilanciamento colore (CB RGB / calibrazione) → 3. Sigmoideo (compressione tonale) → 4. Regolazioni finali (nitidezza, contrasto locale)"><defs><marker id="pa-sigmoid1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="191.5" height="126" rx="10"/><text class="pipe-t" x="105.8" y="77.4" text-anchor="middle">1. Esposizione</text><rect class="pipe-box" x="239.5" y="10" width="191.5" height="126" rx="10"/><text class="pipe-t" x="335.2" y="47.4" text-anchor="middle">2. Bilanciamento</text><text class="pipe-m" x="335.2" y="67.4" text-anchor="middle">colore</text><text class="pipe-m" x="335.2" y="87.4" text-anchor="middle">(CB RGB / calibrazione</text><text class="pipe-m" x="335.2" y="107.4" text-anchor="middle">)</text><rect class="pipe-box" x="469.0" y="10" width="191.5" height="126" rx="10"/><text class="pipe-t" x="564.8" y="67.4" text-anchor="middle">3. Sigmoideo</text><text class="pipe-m" x="564.8" y="87.4" text-anchor="middle">(compressione tonale)</text><rect class="pipe-box" x="698.5" y="10" width="191.5" height="126" rx="10"/><text class="pipe-t" x="794.2" y="57.4" text-anchor="middle">4. Regolazioni finali</text><text class="pipe-m" x="794.2" y="77.4" text-anchor="middle">(nitidezza, contrasto</text><text class="pipe-m" x="794.2" y="97.4" text-anchor="middle">locale)</text><path class="pipe-arr" d="M201.5 73.0H237.5" marker-end="url(#pa-sigmoid1)"/><path class="pipe-arr" d="M431.0 73.0H467.0" marker-end="url(#pa-sigmoid1)"/><path class="pipe-arr" d="M660.5 73.0H696.5" marker-end="url(#pa-sigmoid1)"/></svg>

!!! tip "Regola d'oro: esponi prima, mappa dopo"
    Sigmoid non recupera informazioni perse. L’esposizione deve essere corretta *prima* di attivare sigmoid: il modulo presuppone che i dati in ingresso siano già bilanciati e correttamente esposti[^sigmoid-manual][^filmic-sigmoid-p3].

### Passo 1: Impostazione del grigio medio

La curva sigmoidale ruota attorno al grigio medio: prima di usare sigmoid, regola i mezzitoni a piacere con il modulo `exposure`[^sigmoid-manual]. Come per gli altri tone mapper, la maggior parte del lavoro va fatta con i moduli scene-referred, senza affidare tutto al display transform[^sigmoid-manual].

### Passo 2: Contrasto

Il parametro **Contrast** agisce sulla pendenza della regione lineare centrale della curva sigmoidale[^sigmoid-manual]:

- **Default**: `1.50` (range dello slider `0.70 – 3.00`, valori ammessi `0.10 – 10.00`)
- Valori più alti: compressione più aggressiva, ombre più scure, serve meno esposizione per raggiungere il bianco; valori più bassi permettono di mostrare un range dinamico più ampio[^sigmoid-manual].

!!! warning "Attenzione al contrasto sulla pelle"
    Nei ritratti un contrasto alto accentua le transizioni tonali sulla pelle: controlla sempre il risultato al 100%[^sigmoid-manual].

### Passo 3: Skew

Il parametro **Skew** controlla l’asimmetria della curva: sposta il punto di massimo contrasto lungo l’asse delle esposizioni[^sigmoid-manual][^filmic-sigmoid-p3].

| Valore | Effetto pratico | Uso tipico |
|--------|-----------------|------------|
| `0.00` | Curva simmetrica, massimo contrasto al grigio medio | Default, immagini bilanciate |
| `+0.30` | Compressione inclinata verso le luci; ombre più piatte (*positive skew flattens shadows and compresses highlights*) | Paesaggi con cieli brillanti o soggetti retroilluminati |
| `-0.25` | Ombre più scure e luci più spente (*negative skew creates darker shadows and duller highlights*) | Ritratti in luce soffusa, interni con dettagli nelle ombre |

!!! warning "Skew nei ritratti"
    Per immagini come i ritratti è meglio evitare valori di skew sopra zero, per non avere transizioni dure nei toni della pelle. È particolarmente importante quando `preserve hue` non è al 100%, perché lo skew influenza anche il percorso di tonalità della pelle[^sigmoid-manual].

## Parametri principali

| Parametro | Range | Default | Descrizione |
|-----------|-------|---------|-------------|
| **Contrast** | `0.10 – 10.00` | `1.50` | Pendenza della curva nella regione centrale. Aumenta il contrasto globale lasciando invariato il grigio medio[^sigmoid-manual]. |
| **Skew** | `-1.00 – +1.00` | `0.00` | Asimmetria della curva. Valori positivi appiattiscono le ombre e comprimono le luci; valori negativi scuriscono le ombre e spengono le luci[^sigmoid-manual]. |
| **Color processing** | `per channel`, `rgb ratio` | `per channel` | Modalità di applicazione della curva: `per channel` agisce su RGB separatamente (più potente, ma può alterare l’Hue); `rgb ratio` mantiene i rapporti RGB (preserva meglio il colore, ma meno flessibile)[^sigmoid-manual]. |
| **Preserve hue** *(solo in `per channel`)* | `0% – 100%` | `100%` | Livello di conservazione della tonalità spettrale. `100%` = identico alla modalità `rgb ratio`; `0%` = massima distorsione cromatica (utile per effetti “caldi” in tramonti)[^sigmoid-manual]. |
| **Target black** | `0% – 15%` | `0.0152%` | Valore minimo di output (nero). Di solito lasciato al default. Valori più alti producono un effetto “faded” (meglio usare il *global offset* di color balance rgb)[^sigmoid-manual]. |
| **Target white** | `20% – 1600%` | `100%` | Valore massimo di output (bianco). Di norma da lasciare invariato; serve a clippare il bianco a un’intensità di scena definita[^sigmoid-manual]. |

## Parametri avanzati: Primaries

Espandendo la sezione *Primaries*, si accede a controlli per la gestione cromatica *prima* della mappatura tonale. Valgono **solo per la modalità `per channel`**. Non sono uno strumento di color grading creativo (a differenza del modulo *rgb primaries*, pur con interfaccia simile) ma un punto di partenza ragionevole: si consiglia il preset *smooth* come base[^sigmoid-manual].

| Parametro | Funzione | Valore tipico | Fonte |
|-----------|----------|---------------|-------|
| **Red/Green/Blue attenuation** | Riduce la purezza dei canali primari *prima* della curva sigmoidale. Fa degradare gradualmente ad acromatico anche gli ingressi più puri e luminosi, evitando posterizzazione e chiazze piatte (tipiche ad esempio dei LED blu)[^sigmoid-manual]. | Preset *smooth*: 10% / 10% / 15% | [^sigmoid-manual] |
| **Red/Green/Blue rotation** | Ruota le primarie su cui agiscono le curve per canale, influenzando i percorsi di tonalità verso il bianco nelle luci; di norma non servono grandi variazioni rispetto al preset *smooth*[^sigmoid-manual]. | Preset *smooth*: +2° / −1° / −3° | [^sigmoid-manual] |
| **Recover purity** | Ripristina parzialmente la purezza persa dall’attenuazione. `100%` = tutte le attenuazioni ripristinate; `0%` = nessun ripristino (output garantito entro il gamut delle primarie base). Le rotazioni vengono sempre ripristinate, qualunque sia il valore[^sigmoid-manual]. | Preset *smooth*: 0% | [^sigmoid-manual] |

!!! tip "Perché attenuare *prima* della curva?"
    I colori puri e luminosi tendono a uscire dal gamut del display durante la compressione. Attenuandoli *prima*, anche gli ingressi più puri e luminosi degradano gradualmente ad acromatico nelle luci, evitando posterizzazione e chiazze piatte[^sigmoid-manual].

## Gestione del colore con Sigmoid

Sigmoid offre due approcci distinti alla conservazione cromatica, selezionabili tramite `Color processing`:

### Modalità `rgb ratio`

- Applica la stessa curva sigmoidale a tutti e tre i canali RGB *in proporzione*, mantenendo costanti i rapporti tra R, G e B.
- Risultato: i colori spettrali (es. un rosso puro) rimangono sulla stessa linea cromatica fino al bianco — desaturazione prevedibile e coerente[^sigmoid-manual].
- Vantaggio: zero hue shift, ideale per immagini tecniche o con colori critici (es. prodotti, architettura).
- Svantaggio: minore flessibilità creativa; luci molto intense possono apparire “lavate”.

### Modalità `per channel` + `preserve hue`

- Applica curve sigmoidali *indipendenti* a ciascun canale RGB.
- Con `preserve hue` a `100%`: la tonalità spettrale è preservata (identico alla modalità `rgb ratio`).
- Con `preserve hue` a `0–50%`: introduce una distorsione dell’Hue: i colori intermedi convergono verso i secondari più vicini (tramonti e fuochi gialli, luci blu tendenti al magenta, cieli ciano), in misura maggiore per pixel più luminosi e saturi[^sigmoid-manual].  
- Uso tipico: effetti “cinematografici”, tramonti caldi, luci notturne con dominanti artistiche[^sigmoid-fr].

## Consigli operativi

- **Un solo tone mapper**: di norma si abilita un solo tone mapper per immagine; disattiva `filmic rgb`, AgX o `base curve` prima di abilitare sigmoid[^sigmoid-manual].
- **Per immagini con alta frequenza cromatica (es. LED, vetrine)**: usa `per channel` con attenuazione delle primarie (ad esempio del blu) per evitare posterizzazione e chiazze piatte, regolando `recover purity` a vista[^sigmoid-manual].
- **Per ritratti**: evita valori di `skew` sopra zero, per non avere transizioni dure nei toni della pelle[^sigmoid-manual].
- **Per paesaggi con cieli intensi**: `skew` positivo comprime le luci e appiattisce le ombre; `target white` di norma va lasciato invariato[^sigmoid-manual].

### Esempio: Calibrazione del grigio medio con area picker  
*Da [Filmic and Sigmoid (Part 3)](https://www.youtube.com/watch?v=LQHFOLAN028) (00:52)*  
1. Apri un’immagine con una superficie neutra ben illuminata (es. carta grigia 18%).  
2. Nel modulo `exposure`, clicca sull’icona del rettangolo (`area picker`).  
3. Disegna un rettangolo su un’area omogenea e neutra.  
4. Clicca su **“set middle gray”**: darktable imposta automaticamente `exposure` per portare la media dell’area sul grigio medio (procedura mostrata nel video)[^filmic-sigmoid-p3].  
5. Verifica con il `color picker` che il valore di luminosità sia quello atteso[^filmic-sigmoid-p3].

### Esempio: Correzione di luci LED con attenuazione primaria  
*Da [Filmic & Sigmoid Part 4](https://www.youtube.com/watch?v=4KV9Ic-mPj0) (13:15)*  
1. Attiva la sezione *Primaries* in sigmoid e seleziona `per channel`.  
2. Imposta `blue attenuation`, `red attenuation` e `green attenuation` a vista (i valori puntuali del video non sono verificabili nel manuale).  
3. Regola `recover purity` per bilanciare saturazione e gamut.  
4. Usa `blue rotation` per compensare un leggero viraggio nelle luci al neon[^filmic-sigmoid-p4].  
5. Conferma con l’istogramma RGB: i picchi nei canali primari devono essere smorzati, senza tagli netti a destra[^filmic-sigmoid-p4].

### Esempio: Workflow per ritratto in luce soffusa  
*Da [Filmic and Sigmoid (Part 3)](https://www.youtube.com/watch?v=LQHFOLAN028) (10:45)*  
1. Usa `exposure` per impostare il grigio medio della pelle (leggermente chiaro per un look “luminoso”).  
2. In sigmoid imposta un `Contrast` moderato e uno `Skew` non positivo per evitare transizioni dure sulla pelle.  
3. Seleziona `Color processing = per channel` e un `Preserve hue` alto per minimizzare shift cromatici.  
4. Nella sezione *Primaries*, regola le attenuazioni e `recover purity` per gestire luci da finestra bluastre[^filmic-sigmoid-p3].  
5. Verifica con il `color picker` che la tonalità della pelle resti stabile anche nelle zone più illuminate[^filmic-sigmoid-p3].

## Domande frequenti

### Problema: Sigmoid produce banding su cieli uniformi  
Il manuale non documenta un banding specifico di sigmoid, ma segnala che senza attenuazione delle primarie i colori molto puri e luminosi possono dare posterizzazione e chiazze piatte. Prova ad attivare la sezione *primaries* (in modalità `per channel`, partendo dal preset *smooth*) e riduci il contrasto se la compressione è troppo aggressiva[^sigmoid-manual].

### Problema: Le alte luci appaiono “lavate” in modalità `rgb ratio`  
In `rgb ratio`, la desaturazione è forzata lungo linee spettrali, il che può causare una perdita percettiva di “brillantezza”. Per recuperare vivacità, valuta la modalità `per channel` oppure aggiungi un po' di contrasto locale (`local contrast`) con una maschera parametrica sulle luci[^sigmoid-manual].

### Problema: Voglio cambiare il percorso dei colori saturi verso il bianco
Con `preserve hue = 100%` la tonalità spettrale è preservata (identico a `rgb ratio`) e i colori luminosi si desaturano lungo linee spettrali. Per modificare il percorso di tonalità verso il bianco, abbassa `preserve hue` oppure regola attenuazione e rotazione delle primarie (solo in modalità `per channel`)[^sigmoid-manual].

## Preset integrati

darktable 5.4 include preset preconfigurati per sigmoid, accessibili dal menu a tendina in alto a destra del modulo. I preset sono progettati per workflow specifici e funzionano indipendentemente dalla scelta di `Color processing`[^sigmoid-manual].

| Preset | Quando usarlo | Note |
|---|---|---|
| **smooth** | Base per la maggior parte delle immagini (ritratti, paesaggi neutri) | `Contrast = 1.50`, `Skew = -0.20`, `preserve hue = 0%`, primarie Rec2020 con attenuazione R/G/B `10% / 10% / 15%` e rotazione `+2° / -1° / -3°`[^sigmoid-manual]. |
| **neutral gray** | Resa neutra con mezzitoni più chiari | `Contrast = 1.22`, `Skew = +0.65`, `preserve hue = 100%` |
| **ACES 100-nit like** | Look simile alla trasformata ACES per display SDR | `Contrast = 1.60`, `Skew = -0.20`, `per channel`, `preserve hue = 0%` |
| **Reinhard** | Curva classica di Reinhard | `Contrast = 1.00`, `Skew = 0.00`, `RGB ratio` |

!!! info "Come applicare un preset"
    Clicca sull'icona a forma di freccia verso il basso (▼) nell’angolo in alto a destra del modulo `sigmoid`. Seleziona il preset desiderato: i parametri verranno caricati immediatamente e applicati in tempo reale[^sigmoid-manual].

## Riferimenti visuali

![Interfaccia del modulo sigmoid (Sigmoideo) in darktable](../images/ui-sigmoid.png)
*Il modulo «sigmoid» (Sigmoideo) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- 📘 **Manuale ufficiale darktable — Sigmoid**  
  [https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/sigmoid/](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/sigmoid/)  
  Documentazione tecnica completa, con descrizioni precise dei parametri e note sulla pipeline[^sigmoid-manual].

- ▶️ **Filmic & Sigmoid Part 4 — Video tutorial (A Dabble in Photography)**  
  [https://www.youtube.com/watch?v=4KV9Ic-mPj0](https://www.youtube.com/watch?v=4KV9Ic-mPj0)  
  Confronto diretto sigmoid vs filmic su immagini reali, con focus su gestione alte luci e curve tonali[^filmic-sigmoid-p4].

- ▶️ **Filmic and Sigmoid (Part 3) — Video tutorial (A Dabble in Photography)**  
  [https://www.youtube.com/watch?v=LQHFOLAN028](https://www.youtube.com/watch?v=LQHFOLAN028)  
  Spiegazione teorica di `contrast` e `skew`, con dimostrazioni pratiche su ritratti e paesaggi[^filmic-sigmoid-p3].

- 🌐 **Comparaison du traitement avec filmique et sigmoid — darktable.fr**  
  [https://darktable.fr/posts/2023/01/comparaison-filmique-v5-sigmoid/](https://darktable.fr/posts/2023/01/comparaison-filmique-v5-sigmoid/)  
  Analisi comparativa in francese, con esempi su 4 immagini RAW diverse[^sigmoid-fr].

## Fonti

[^sigmoid-manual]: darktable user manual - sigmoid, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/sigmoid/
[^filmic-sigmoid-p3]: [ENG] Filmic and Sigmoid (Part 3), https://www.youtube.com/watch?v=LQHFOLAN028
[^filmic-sigmoid-p4]: [ENG] Filmic & Sigmoid Part 4, https://www.youtube.com/watch?v=4KV9Ic-mPj0
[^sigmoid-fr]: [EN] Comparaison du traitement avec filmique V5 et sigmoid, https://darktable.fr/posts/2023/01/comparaison-filmique-v5-sigmoid/
