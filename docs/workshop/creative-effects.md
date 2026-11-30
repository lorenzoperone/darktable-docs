# Effetto Orton ed effetto Dragan

L’**Orton effect** e il **Dragan effect** sono due tecniche di post-produzione che creano un’atmosfera onirica, luminosa e drammatica rispettivamente:  
- **Orton**: glow morbido, etereo, con alta luminosità e leggera sfocatura — ideale per paesaggi, fiori e ritratti delicati[^orton-video].  
- **Dragan**: contrasto esploso, dettagli iper-definiti, ombre profonde e luci incandescenti — nato per ritratti drammatici e street photography[^dragon-video].  

Entrambi *non esistono come moduli nativi singoli* in darktable, ma si costruiscono combinando moduli esistenti nella pipeline scene-referred. Il modulo `soften` implementa l’Orton in modo semplificato, mentre il Dragan richiede un flusso avanzato: un duplicato preparato a parte (`blur`, `invert`) da sovrapporre con `composite`, più `sigmoid` e maschere locali[^orton-video][^dragon-video].

!!! tip "Perché non usare preset esterni?"
    I preset `.dtstyle` (es. *Red Max Payne*, *Lomo’s Effect*)[^maxpayne][^lomos] offrono scorciatoie stilistiche, ma **non replicano fedelmente Orton/ Dragán**, perché mancano del controllo fine sulla fusione dei livelli e sulla gestione della gamma dinamica. Usali solo come punto di partenza — non come soluzione definitiva[^orton-video].

---

## Panoramica del flusso di lavoro

Entrambi gli effetti richiedono una **duplicazione dell’immagine**: il duplicato si prepara a parte e si trascina nel modulo `composite`, che lo sovrappone all’immagine in lavorazione (vedi [composite](../modules/composite.md)). Del duplicato viene calcolata solo la parte di pixelpipe *fino a composite*, quindi completa prima la sua modifica[^composite-manual].

```mermaid
flowchart TD
    A["1. Correzioni base<br/>(esposizione, WB,<br/>correzione obiettivo)"] --> B["2. Duplica livello<br/>(sfocatura Orton /<br/>inversione Dragan)"] --> C["3. Composite<br/>(trascina il duplicato,<br/>regola opacity)"] --> D["4. Tone mapping<br/>(AGX/Sigmoid)"] --> E["5. Ritocchi locali<br/>(contrasto, nitidezza,<br/>colore)"]
```

!!! warning "Composite importa il duplicato a 8 bit"
    L’immagine sovrapposta entra a soli 8 bit per pixel: modifiche pesanti *dopo* `composite` possono produrre banding. Fai il più possibile prima del modulo e, se compare banding, sposta `composite` dopo `output color profile`[^composite-manual].

---

## Flusso pratico: Orton Effect con `soften`

Il metodo più rapido e controllabile per l’Orton è usare il modulo `soften`, progettato appositamente per replicare il processo analogico di Michael Orton[^soften-manual].

### Passo 1: Preparazione base
- Applica `exposure`: regola l’esposizione globale a **0.00 EV** (non sovraesporre prima di soften).
- Usa `white balance`: imposta un bilanciamento neutro (es. preset *Daylight* o pipetta su grigio neutro).
- Attiva `lens correction`: correggi distorsione e vignettatura (**distortion = 1.000**, **vignetting = 1.000**)[^dragon-video].

### Passo 2: Configurazione `soften`
Attiva il modulo `soften` e imposta:

| Parametro | Valore consigliato | Perché |
|-----------|---------------------|--------|
| **size** | `25–40%` | Controlla l’intensità della sfocatura. Valori >40% generano un glow eccessivo e perdita di dettaglio[^orton-video]. |
| **saturation** | `80–100%` | Aumenta la vividezza del livello sfocato, fondamentale per il glow cromatico[^orton-video]. |
| **brightness** | `+0.70–+1.20 EV` | Sovraesposizione del livello sfocato: +1.00 EV è il valore standard per Orton[^soften-manual]. |
| **mix** | `45–55%` | Bilancia tra immagine nitida (base) e sfocata (glow). 50% = fusione perfetta[^soften-manual]. |

### Passo 3: Affinamento finale
- Aggiungi `AGX`: usa **Contrast = 2.20–2.60** (non >3.00, altrimenti il glow diventa artificiale)[^orton-video].
- Attenua leggermente il blu nella sezione *primaries* di `AGX` (**blue attenuation**) per evitare clipping nei cieli[^dt54-update].
- Applica `vignetting`: bordo scuro sottile (**strength = -15%**, **radius = 70%**) per focalizzare l’attenzione sul centro[^lomos].

---

## Flusso pratico: Dragan Effect con `composite`

Il Dragan richiede un duplicato **sfocato e invertito** da sovrapporre all’originale con `composite`. È un flusso avanzato; i parametri qui sotto vengono dal video e non sono verificati[^dragon-video].

### Passo 1: Creazione dei livelli
1. Clicca su **Duplicate** (icona copia nel pannello sinistro) → crea una copia.
2. Nella copia, applica:
   - `blur`: **blur_type = gaussian**, **blur_radius = 18–22 px** (valore dipende dalla risoluzione: 20 px per 6000px larghezza)[^dragon-video].
   - `invert`: cerca il modulo `invert` con la ricerca moduli (nota: lavora sui dati raw, all'inizio della pipeline).
3. Torna all’immagine originale, attiva `composite` e trascina il duplicato dalla filmstrip nel riquadro *drop image from filmstrip here*.

### Passo 2: Configurazione `composite`
Nel modulo `composite` i controlli sono **opacity**, **rotation**, **scale**, **scale on**, **alignment**, **x offset** e **y offset**[^composite-manual]. Per il Dragan serve soprattutto **opacity**: tienila sotto il 100% perché traspaia l’originale e regolala a occhio. Blend mode e maschere non fanno parte dei controlli propri del modulo (esiste solo la sezione di blending standard in fondo, non descritta dal manuale per composite).

### Passo 3: Rafforzamento del contrasto
- Aggiungi `sigmoid` per il tone mapping.
  - **contrast** = `1.80–2.20` (default 1,5)  
  - **skew** = `0.00` (regolare per spostare il contrasto verso ombre o luci)  
  - **target black** / **target white** = lasciare ai default[^dragon-video].

- Usa `local contrast`: applica una maschera sul volto/soggetto con **detail = 110–130%**, **highlights = 60%**, **shadows = 40%** per enfatizzare texture senza bruciare le luci[^dragon-video].

---

## Parametri chiave a confronto

| Effetto | Modulo chiave | Parametro | Valore tipico | Osservazione pratica |
|---------|----------------|------------|----------------|------------------------|
| **Orton** | `soften` | `size` | `34.55%` | Valori >45% rendono l’immagine “appannata”: controlla zoom 100% sui bordi[^orton-video]. |
| **Orton** | `soften` | `brightness` | `+1.00 EV` | Se l’immagine appare troppo lavata, riduci a `+0.70 EV` e aumenta `saturation`[^soften-manual]. |
| **Dragan** | `blur` | `blur_radius` | `20 px` | Su immagini <4000px, usa `12–15 px`. Troppo poco → nessun effetto; troppo → artefatti da aliasing[^dragon-video]. |
| **Entrambi** | `AGX` | `Shoulder power` | `1.20–1.40` | Riduci rispetto al default per preservare i dettagli nelle luci glow/drammatiche[^agx-guide]. |

---

## Walkthrough da video tutorial

### Esempio: Orton con blur + composite (metodo alternativo)
*Da [The Orton effect in darktable](https://www.youtube.com/watch?v=OF7ZcDPQfeM) (03:30–07:40)*  
1. Duplica l’immagine → nella copia applica `blur` con **blur_radius = 20 px**, **blur_type = gaussian**.  
2. Attiva `composite` sull’originale, trascina il duplicato e regola **opacity** a occhio.  
3. Aggiungi `sigmoid`: **contrast = 1.90**, **skew** e **target black/white** ai default[^orton-video].  
4. Usa `color balance rgb`: attiva **shadows lift** con **red = 1.05**, **green = 0.98**, **blue = 0.92**, per riscaldare le ombre senza alterare i toni medi[^orton-video].  

### Esempio: Dragan con doppia maschera locale
*Da [The Dragan effect in darktable](https://www.youtube.com/watch?v=EuvG0lh8OB8) (04:20–08:15)*  
1. Duplica l’immagine → nella copia applica `blur` (**radius = 21 px**) + `invert`.  
2. Attiva `composite`, trascina il duplicato e regola **opacity**.  
3. Nell’originale, aggiungi `local contrast`: **mode = local laplacian**, **detail = 125%**, **highlights = 50%**, **shadows = 45%**, **mid-tone range = 0.52**.  
4. Disegna una maschera a mano sul volto (forma irregolare), poi imposta **feathering radius = 8 px**, **blurring radius = 3 px**, **mask contrast = +0.25**, **mask opacity = +0.15**[^dragon-video].  
5. Infine, applica `color balance rgb`: **global vibrance** al massimo del cursore (100%), **contrast = 2.05**, **contrast gray fulcrum = 18.5%**, **white fulcrum = +0.15 EV**[^dragon-video].

---

## Domande frequenti

### Problema: Il glow Orton appare "sporco" o con artefatti cromatici
Questo accade quando `soften` è applicato su un'immagine con bilanciamento bianco instabile o con saturazione eccessiva. Risolvi impostando prima `white balance` con la pipetta su un'area neutra (grigio chiaro), quindi limitando `saturation` in `soften` a ≤95% e verificando che `exposure` sia ≥ -0.20 EV prima del modulo[^soften-manual].  

### Problema: Il Dragan produce ombre "piatte" e prive di dettaglio
La causa è quasi sempre un `blur_radius` troppo elevato (>25 px su immagini 6000px) o un `opacity` in `composite` troppo vicino a 100%. Riduci `blur_radius` a 18–20 px e abbassa `opacity`; aggiungi poi `local contrast` con **shadows = 40–45%**, **detail = 115%**, applicato tramite maschera sulle zone d’ombra[^dragon-video].  

### Problema: L’effetto scompare dopo l’esportazione in JPEG
Se nei gradienti compare banding, ricorda che `composite` importa il duplicato a 8 bit: sposta `composite` dopo `output color profile`[^composite-manual]. Puoi anche usare `dither or posterize` per attenuare il banding[^dither-manual].  

---

## Consigli operativi

!!! tip "Workflow ottimale per entrambi"
    1. Lavora sempre su **copia duplicata**, mai sull’originale.  
    2. Usa **snapshot** per salvare stati intermedi (*Original*, *Orton base*, *Dragan full*).  
    3. Prima di esportare, verifica con `scopes` → `histogram`: il picco delle luci deve essere a **~95–98%**, mai al 100% (clipping)[^dragon-video].

!!! warning "Cosa evitare assolutamente"
    - **Usare `soften` dopo `AGX`**: il glow viene compresso prematuramente → risultato opaco[^orton-video].  
    - **Aumentare `saturation` oltre il 100% in `soften`**: introduce artefatti cromatici irreversibili[^soften-manual].

!!! info "Ottimizzazione per prestazioni"
    Su immagini ad alta risoluzione (>24 MP), riduci temporaneamente la preview con **zoom = 1:2** durante l’editing di `soften` o `composite`. Questo riduce il carico CPU/GPU senza compromettere la precisione dei parametri. Ripristina il 1:1 prima del controllo finale[^performance-tips].

---

## Risorse utili

- [Video tutorial Orton in darktable (inglese)](https://www.youtube.com/watch?v=OF7ZcDPQfeM) — metodo `soften`, `blur` + `composite`[^orton-video]  
- [Video tutorial Dragan in darktable (inglese)](https://www.youtube.com/watch?v=EuvG0lh8OB8) — flusso completo con `composite`, `invert`, `sigmoid`[^dragon-video]  
- [Manuale ufficiale `soften`](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/soften/) — documentazione tecnica completa[^soften-manual]  
- [Manuale ufficiale `composite`](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/composite/) — controlli e limiti del modulo[^composite-manual]  
- [Manuale ufficiale `dither or posterize`](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/dither-or-posterize/) — guida alla prevenzione del banding[^dither-manual]  
- [Manuale ufficiale `color balance rgb`](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-balance-rgb/) — controllo avanzato della tonalità e cromia[^color-balance-rgb-manual]  

---

## Fonti

[^orton-video]: A Dabble in Photography, *The Orton effect in darktable*, YouTube, 2026. URL: https://www.youtube.com/watch?v=OF7ZcDPQfeM
[^dragon-video]: A Dabble in Photography, *The Dragan effect in darktable*, YouTube, 2026. URL: https://www.youtube.com/watch?v=EuvG0lh8OB8
[^soften-manual]: darktable User Manual v4.8, *soften module*, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/soften/
[^composite-manual]: darktable 5.6 user manual, *composite* (§ 8.2.20); https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/composite/
[^maxpayne]: darktable.fr, *Style Red Max Payne Effect*, 2016. URL: https://darktable.fr/posts/2016/03/style-red-max-payne-effect/
[^lomos]: darktable.fr, *Style Lomo's Effect*, 2016. URL: https://darktable.fr/posts/2016/04/style-lomos-effect/
[^dt54-update]: darktable 5.4 Release Notes, *AGX as default tone mapper*, https://github.com/darktable-org/darktable/releases/tag/release-5.4.0
[^agx-guide]: darktable Documentation, *AGX Tone Mapping Guide*, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/agx/
[^dither-manual]: darktable User Manual v4.8, *dither or posterize module*, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/dither-or-posterize/
[^color-balance-rgb-manual]: darktable User Manual v4.8, *color balance rgb module*, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-balance-rgb/
[^performance-tips]: darktable User Manual v4.8, *Performance tuning guide*, https://docs.darktable.org/usermanual/development/en/preferences-settings/performance/
