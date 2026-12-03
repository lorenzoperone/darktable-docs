# Aberrazioni cromatiche (chromatic aberrations)

Il modulo **chromatic aberrations** corregge le aberrazioni cromatiche trasversali (TCA) *dopo* la demosaicizzazione, quindi funziona su immagini già convertite in RGB — a differenza del modulo `raw chromatic aberrations`, che opera direttamente sui dati RAW Bayer[^chromatic-aberrations-manual]. A differenza di `raw chromatic aberrations`, non richiede dati RAW in ingresso, quindi è adatto anche a immagini non-RAW e a sensori non Bayer[^chromatic-aberrations-manual].

!!! info "TCA ≠ LCA: due fenomeni distinti"
    Le **aberrazioni cromatiche trasversali (TCA)** compaiono come bordi colorati (rosso/ciano o blu/giallo) lungo i contorni ad alto contrasto, specialmente ai bordi dell’immagine. Sono causate da una dispersione angolare delle lunghezze d’onda diverse e sono *correggibili*. Le **aberrazioni cromatiche longitudinali (LCA)**, invece, appaiono come frange di colore su tutta l’area di un oggetto fuori fuoco (es. bokeh verde/rossastro) e richiedono approcci diversi (come il modulo deprecato `defringe`[^defringe-manual]). Il modulo `chromatic aberrations` **non corregge LCA**[^chromatic-aberrations-manual].

## Panoramica

Le aberrazioni cromatiche si manifestano principalmente come:

- **Bordi rossi/ciani** lungo i contorni ad alto contrasto
- **Bordi blu/gialli** lungo i contorni ad alto contrasto

Il modulo `chromatic aberrations` usa un canale colore scelto dall’utente (*guide*) come riferimento per correggere gli altri canali[^chromatic-aberrations-manual].

A differenza del modulo `lens correction`, che corregge TCA usando profili Lensfun o metadati incorporati, `chromatic aberrations` opera in uno spazio RGB già elaborato e offre un controllo più fine e visivo[^chromatic-aberrations-manual][^lens-correction-manual].

### Flusso di lavoro consigliato

Il flusso ottimale per la correzione TCA è gerarchico e sequenziale[^chromatic-aberrations-manual]:

<svg class="pipe" viewBox="0 0 900 126" role="img" aria-label="1. Correzione primaria (correzione obiettivo, slider TCA) → 2. Affinamento con aberrazioni cromatiche → 3. Correzione locale con maschere"><defs><marker id="pa-chromaticaberrations1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="144.0" y="47.4" text-anchor="middle">1. Correzione primaria</text><text class="pipe-m" x="144.0" y="67.4" text-anchor="middle">(correzione obiettivo,</text><text class="pipe-m" x="144.0" y="87.4" text-anchor="middle">slider TCA)</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="450.0" y="57.4" text-anchor="middle">2. Affinamento con</text><text class="pipe-m" x="450.0" y="77.4" text-anchor="middle">aberrazioni cromatiche</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="756.0" y="57.4" text-anchor="middle">3. Correzione locale</text><text class="pipe-m" x="756.0" y="77.4" text-anchor="middle">con maschere</text><path class="pipe-arr" d="M278.0 63.0H314.0" marker-end="url(#pa-chromaticaberrations1)"/><path class="pipe-arr" d="M584.0 63.0H620.0" marker-end="url(#pa-chromaticaberrations1)"/></svg>

!!! tip "Correggi prima nel modulo lens correction"
    La correzione TCA nel modulo [`lens correction`](lens-correction.md) è il primo passo consigliato dal manuale: attenua la TCA il più possibile con i cursori TCA di `lens correction`, poi passa a `chromatic aberrations`[^chromatic-aberrations-manual].

### Passo 1: Preparazione con lens correction

Prima di attivare `chromatic aberrations`, assicurati che:

- Il modulo `lens correction` sia abilitato e configurato con un profilo Lensfun valido o metadati incorporati[^lens-correction-manual]
- La casella **TCA override** sia deselezionata (per usare i parametri automatici) o, se selezionata, che i valori `TCA red` e `TCA blue` siano regolati finemente[^lens-correction-manual]
- Non usare insieme la correzione TCA di `lens correction` e il modulo `raw chromatic aberrations`: i due moduli entrano in conflitto[^raw-chromatic-aberrations-manual]

### Passo 2: Attivazione e impostazione base

1. Attiva il modulo `chromatic aberrations`
2. Aumenta temporaneamente **strength** per vedere meglio l’effetto[^chromatic-aberrations-manual]
3. Aumenta **radius** (il cursore più importante del modulo; default `5`, range `1`–`500`) fino a quando i bordi colorati scompaiono; se non basta, prova `very large chromatic aberrations`[^chromatic-aberrations-manual]
4. Scegli la **guide** che dà il miglior risultato in termini di nitidezza e artefatti
5. Riduci **strength** (default `0.50`, range `0`–`4`) per non desaturare troppo i colori[^chromatic-aberrations-manual]

### Passo 3: Selezione del canale guida

Il parametro **guide** determina quale canale RGB viene usato come riferimento per correggere gli altri[^chromatic-aberrations-manual]. Se alcuni canali sono sfocati, usa il canale più nitido; se compaiono artefatti, prova a cambiare guida:

| Guida | Comportamento | Quando usarla |
|--------|----------------|----------------|
| **Red** | Canale R come riferimento | Se è il canale più nitido o se la guida verde dà artefatti |
| **Green** | Canale G come riferimento | **Default**[^chromatic-aberrations-manual] |
| **Blue** | Canale B come riferimento | Se è il canale più nitido o se la guida verde dà artefatti |

!!! warning "Evita guide errate"
    Scegli la guida che dà il miglior risultato in termini di nitidezza e artefatti; se non sei sicuro, mantieni `Green`[^chromatic-aberrations-manual].

## Parametri principali

| Parametro | Range | Default | Descrizione |
|-----------|--------|---------|-------------|
| **guide** | `Red`, `Green`, `Blue` | `Green` | Canale di riferimento per la correzione degli altri canali[^chromatic-aberrations-manual] |
| **radius** | `1 – 500` (cursore consigliato 1–20) | `5` | Raggio dell’effetto. Aumenta fino a eliminare i bordi: è il cursore più importante del modulo[^chromatic-aberrations-manual] |
| **strength** | `0 – 4` | `0.50` | Funziona da salvaguardia: bilancia la correzione e la conservazione dei colori. Valori alti possono causare overshooting e bleeding ai bordi[^chromatic-aberrations-manual] |
| **correction mode** | `standard`, `brighten only`, `darken only` | `standard` | Limita la correzione ai pixel da schiarire o da scurire; da combinare con blend mode R/G/B e istanze multiple[^chromatic-aberrations-manual] |
| **very large chromatic aberrations** | `off` / `on` | `off` | Rende l’algoritmo iterativo per ridurre aberrazioni cromatiche molto grandi[^chromatic-aberrations-manual] |

## Strategie avanzate

Per casi complessi, il manuale ufficiale suggerisce approcci multi-istanza e mirati[^chromatic-aberrations-manual]:

### Multi-istanza con modalità distinte

Crea due istanze separate del modulo:

- **Istanza 1**: `correction mode = brighten only`
- **Istanza 2**: `correction mode = darken only`

È anche possibile usare più istanze a bassa `strength` per correggere poco alla volta senza degradare i colori[^chromatic-aberrations-manual].

### Maschere parametriche

Usa maschere per applicare la correzione solo dove serve:

- Usa una maschera parametrica o disegnata per limitare la correzione alle zone con bordi colorati
- Questo preserva la saturazione nelle aree prive di aberrazioni[^chromatic-aberrations-manual]

### Blend mode RGB

Combina il modulo con blend mode specifici:

- `RGB Red`: applica la correzione *solo* al canale rosso → utile se solo il rosso è sfasato
- `RGB Green`: applica la correzione *solo* al canale verde
- `RGB Blue`: applica la correzione *solo* al canale blu → utile per frange gialli isolate[^chromatic-aberrations-manual]

## Confronto con moduli correlati

| Modulo | Dati di ingresso | Momento nella pipeline | Note chiave |
|--------|------------------|--------------------------|--------------|
| **`lens correction`** | RGB | Dopo la demosaicizzazione, prima di `input color profile` | Usa profili Lensfun/metadati; migliore precisione; **primo passo obbligatorio**[^lens-correction-manual] |
| **`raw chromatic aberrations`** | Solo RAW Bayer | Prima di `demosaic` | Corregge le aberrazioni sui dati RAW; **non usarlo insieme alla correzione TCA di `lens correction`** (rischio di sovracorrezione)[^raw-chromatic-aberrations-manual] |
| **`chromatic aberrations`** | RGB (qualsiasi formato) | Subito dopo `lens correction`, prima di `input color profile` | Controllo visivo diretto; ideale per affinamento; **secondo passo**[^chromatic-aberrations-manual] |
| **`(deprecated) defringe`** | Lab | Modulo deprecato | Obsoleto da darktable 3.6; **non usare**[^defringe-manual] |

!!! warning "Non combinare raw chromatic aberrations e lens correction"
    L’uso simultaneo causa sovracorrezione e artefatti visibili (es. bordi “doppi” o frange invertite). Se usi `raw chromatic aberrations`, disattiva la correzione TCA di `lens correction`[^raw-chromatic-aberrations-manual][^lens-correction-manual].

### Esempio: Workflow video tutorial (A Dabble in Photography)
*Da [ENG] darktable 3.8 What is new? (timestamp 1:45–3:20)*[^video-dabble-38]
1. Apri l’immagine con evidenti bordi ciano lungo i contorni laterali (es. silhouette di un edificio contro il cielo).
2. Attiva `lens correction`, verifica che `TCA override` sia **deselezionato**, e conferma che il profilo Lensfun per il tuo obiettivo (es. `Sigma 14mm f/1.8 DG HSM Art`) sia caricato correttamente.
3. Passa a `chromatic aberrations`, imposta `guide = Green` e regola `radius` e `strength`.
4. Attiva `correction mode = brighten only` e osserva la scomparsa dei bordi ciano sulle zone chiare.
5. Aggiungi una seconda istanza del modulo con `correction mode = darken only` per correggere le frange nelle zone scure.
6. Usa la vista `zoom 1:1` per verificare che non siano presenti artefatti di sovracorrezione (es. bordi blu invertiti).

## Domande frequenti

### Problema: La correzione introduce bordi colorati "inversi" (es. ciano diventa rosso)
Questo indica una sovracorrezione o una guida errata. Riduci `strength` e prova a cambiare `guide`. Se persiste, diminuisci `radius` gradualmente fino a stabilizzare i bordi[^discussion-pixls-2023-05].

### Problema: I bordi rimangono visibili anche con `radius` e `strength` elevati
Ciò suggerisce che la TCA è molto estrema. Abilita `very large chromatic aberrations` (rende l’algoritmo iterativo) e ripeti la regolazione[^chromatic-aberrations-manual].

### Problema: La correzione sembra "sciolta" o genera artefatti di sfocatura
Verifica che il modulo `chromatic aberrations` sia posizionato **dopo** `lens correction` e **prima** di `input color profile` (ordine predefinito della pipeline). Una posizione errata nella pipeline può amplificare gli artefatti[^discussion-darktable-org-2024-02].

## Preset integrati

Il modulo `chromatic aberrations` non include preset integrati: i parametri si regolano a mano (o si salvano come preset personali).

## Riferimenti visuali

![Interfaccia del modulo chromatic aberrations (Aberrazioni cromatiche) in darktable](../images/ui-chromatic-aberrations.png)
*Il modulo «chromatic aberrations» (Aberrazioni cromatiche) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- 📘 [Manuale ufficiale darktable — chromatic aberrations](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/chromatic-aberrations/)  
- 📘 [Manuale ufficiale darktable — lens correction](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/lens-correction/)  
- 📘 [Manuale ufficiale darktable — raw chromatic aberrations](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/raw-chromatic-aberrations/)  
- 📘 [Manuale ufficiale darktable — (deprecated) defringe](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/defringe/)  
- ▶️ [Video tutorial: Chromatic Aberration Workflow (A Dabble in Photography)](https://www.youtube.com/watch?v=5smugZ5pXN0) — sezione “Lens correction & TCA” (min. 1:45–3:20)

## Fonti

[^chromatic-aberrations-manual]: darktable user manual - chromatic aberrations, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/chromatic-aberrations/#
[^lens-correction-manual]: darktable user manual - lens correction, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/lens-correction/#
[^raw-chromatic-aberrations-manual]: darktable user manual - raw chromatic aberrations, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/raw-chromatic-aberrations/#
[^defringe-manual]: darktable user manual - (deprecated) defringe, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/defringe/#
[^video-dabble-38]: [ENG] darktable 3.8 What is new?, https://www.youtube.com/watch?v=5smugZ5pXN0
[^discussion-pixls-2023-05]: PIXLS.US discussion thread “TCA inversion after correction”, https://discuss.pixls.us/t/tca-inversion-after-correction/21847
[^discussion-darktable-org-2024-02]: darktable.org forum “Artifacts with chromatic aberrations module”, https://discuss.darktable.org/t/artifacts-with-chromatic-aberrations-module/19442
