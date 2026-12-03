# Effetto Orton ed effetto Dragan

L’**Orton effect** e il **Dragan effect** sono due tecniche di post-produzione che creano un’atmosfera onirica, luminosa e drammatica rispettivamente:  
- **Orton**: glow morbido, etereo, con alta luminosità e leggera sfocatura — ideale per paesaggi, fiori e ritratti delicati[^orton-video].  
- **Dragan**: contrasto esploso, dettagli iper-definiti, ombre profonde e luci incandescenti — nato per ritratti drammatici e street photography[^dragon-video].  

Entrambi *non esistono come moduli nativi singoli* in darktable, ma si costruiscono combinando moduli esistenti nella pipeline scene-referred. Il modulo `soften` implementa l’Orton in modo semplificato, mentre il Dragan richiede un flusso avanzato: un duplicato preparato a parte (`blurs` e un'inversione dei toni) da sovrapporre con `composite`, più `sigmoid` e maschere locali[^orton-video][^dragon-video].

!!! info "Valori dai video"
    I valori numerici citati in questa pagina vengono dai video-tutorial e **non sono raccomandazioni verificate**: sono esempi. Dove un valore cade fuori dal campo reale del cursore, è stato corretto o tolto (verifica sui sorgenti di darktable 5.6.2). Regola sempre a occhio.

!!! tip "Perché non usare preset esterni?"
    I preset `.dtstyle` (es. *Red Max Payne*, *Lomo’s Effect*)[^maxpayne][^lomos] offrono scorciatoie stilistiche, ma **non replicano fedelmente Orton/ Dragán**, perché mancano del controllo fine sulla fusione dei livelli e sulla gestione della gamma dinamica. Usali solo come punto di partenza — non come soluzione definitiva[^orton-video].

---

## Panoramica del flusso di lavoro

Entrambi gli effetti richiedono una **duplicazione dell’immagine**: il duplicato si prepara a parte e si trascina nel modulo `composite`, che lo sovrappone all’immagine in lavorazione (vedi [composite](../modules/composite.md)). Del duplicato viene calcolata solo la parte di pixelpipe *fino a composite*, quindi completa prima la sua modifica[^composite-manual].

<svg class="pipe" viewBox="0 0 900 266" role="img" aria-label="1. Correzioni base (esposizione, WB, correzione obiettivo) → 2. Duplica livello (sfocatura Orton / inversione Dragan) → 3. Composite (trascina il duplicato, regola opacity) → 4. Tone mapping (AGX/Sigm"><defs><marker id="pa-creativeeffects1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="144.0" y="47.4" text-anchor="middle">1. Correzioni base</text><text class="pipe-m" x="144.0" y="67.4" text-anchor="middle">(esposizione, WB,</text><text class="pipe-m" x="144.0" y="87.4" text-anchor="middle">correzione obiettivo)</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">2. Duplica livello</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">(sfocatura Orton /</text><text class="pipe-m" x="450.0" y="87.4" text-anchor="middle">inversione Dragan)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Composite</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">(trascina il duplicato,</text><text class="pipe-m" x="756.0" y="87.4" text-anchor="middle">regola opacity)</text><rect class="pipe-box" x="163.0" y="150" width="268.0" height="106" rx="10"/><text class="pipe-t" x="297.0" y="197.4" text-anchor="middle">4. Tone mapping</text><text class="pipe-m" x="297.0" y="217.4" text-anchor="middle">(AGX/Sigmoid)</text><rect class="pipe-box" x="469.0" y="150" width="268.0" height="106" rx="10"/><text class="pipe-t" x="603.0" y="187.4" text-anchor="middle">5. Ritocchi locali</text><text class="pipe-m" x="603.0" y="207.4" text-anchor="middle">(contrasto, nitidezza,</text><text class="pipe-m" x="603.0" y="227.4" text-anchor="middle">colore)</text><path class="pipe-arr" d="M278.0 63.0H314.0" marker-end="url(#pa-creativeeffects1)"/><path class="pipe-arr" d="M584.0 63.0H620.0" marker-end="url(#pa-creativeeffects1)"/><path class="pipe-arr" d="M756.0 116.0V133.0H297.0V148.0" marker-end="url(#pa-creativeeffects1)"/><path class="pipe-arr" d="M431.0 203.0H467.0" marker-end="url(#pa-creativeeffects1)"/></svg>

!!! warning "Composite importa il duplicato a 8 bit"
    L’immagine sovrapposta entra a soli 8 bit per pixel: modifiche pesanti *dopo* `composite` possono produrre banding. Fai il più possibile prima del modulo e, se compare banding, sposta `composite` dopo `output color profile`[^composite-manual].

---

## Flusso pratico: Orton Effect con `soften`

Il metodo più rapido e controllabile per l’Orton è usare il modulo `soften`, progettato appositamente per replicare il processo analogico di Michael Orton[^soften-manual].

### Passo 1: Preparazione base
- Imposta un'esposizione corretta con `exposure`.
- Usa `white balance` per un bilanciamento neutro (pipetta su un grigio neutro).
- Se serve, attiva `lens correction` per distorsione e vignettatura dell'obiettivo.

### Passo 2: Configurazione `soften`
Attiva il modulo `soften`. Controlli e campo reale (sorgente 5.6.2)[^src-soften]:

| Parametro | Intervallo | Default | Descrizione |
|-----------|-----------|---------|-------------|
| **size** | 0–100 % | 50 % | Intensità della sfocatura |
| **saturation** | 0–100 % | 100 % | Saturazione della copia sfocata |
| **brightness** | −2…+2 EV | +0,33 EV | Luminosità (sovraesposizione) della copia sfocata |
| **mix** | 0–100 % | 50 % | Miscela tra immagine nitida e copia sfocata |

Parti dai default e regola a occhio: i valori dei video (size 25–40 %, brightness intorno a +1 EV) sono solo esempi non verificati.

!!! note "Soften lavora in display-referred"
    Secondo il manuale, `soften` ha input e output *display-referred*. Non dare per scontato un ordine rispetto al tone mapper: controlla la posizione nella pixelpipe con l'ordine dei moduli[^soften-manual].

### Passo 3: Affinamento finale
- Aggiungi `AGX` per il tone mapping. Nel video il contrasto è alzato rispetto al default (nel sorgente il default è 3,0, intervallo 0,1–10): valore da regolare a occhio[^src-agx].
- Nella sezione *primaries* di `AGX`, *blue attenuation* (0–0,99, default 0) riduce la purezza del blu prima della curva e aiuta a evitare i blu posterizzati[^manuale-agx].
- Applica `vignetting` con una luminosità negativa e transizione ampia (**brightness** −1…+1, default −0,5; **fall-off start** e **fall-off radius** in %) per portare l'attenzione sul centro[^src-vignette].

---

## Flusso pratico: Dragan Effect con `composite`

Il Dragan richiede un duplicato **sfocato e invertito** da sovrapporre all’originale con `composite`. È un flusso avanzato; i parametri qui sotto vengono dal video e non sono verificati[^dragon-video].

### Passo 1: Creazione dei livelli
1. Clicca su **Duplicate** (icona copia nel pannello sinistro) → crea una copia.
2. Nella copia, applica:
   - `blurs`: **blur type = gaussian**, **blur radius** in px (intervallo 4–256, default 8). Nel video si usano circa 18–22 px su immagini grandi: valore dipende dalla risoluzione e non è verificato[^src-blurs].
   - Un'**inversione dei toni**. Attenzione: il modulo `invert` di darktable è **deprecato** e serve a invertire i negativi su dati raw (il manuale rimanda a `negadoctor`), quindi non è lo strumento per questo effetto. Il metodo per invertire la copia mostrato nel video non è stato verificato[^src-invert].
3. Torna all’immagine originale, attiva `composite` e trascina il duplicato dalla filmstrip nel riquadro *drop image from filmstrip here*.

### Passo 2: Configurazione `composite`
Nel modulo `composite` i controlli sono **opacity**, **rotation**, **scale**, **scale on**, **alignment**, **x offset** e **y offset**[^composite-manual]. Per il Dragan serve soprattutto **opacity**: tienila sotto il 100% perché traspaia l’originale e regolala a occhio. Blend mode e maschere non fanno parte dei controlli propri del modulo (esiste solo la sezione di blending standard in fondo, non descritta dal manuale per composite).

### Passo 3: Rafforzamento del contrasto
- Aggiungi `sigmoid` per il tone mapping.
  - **contrast**: default 1,5; nel video 1,8–2,2 (valore da regolare)  
  - **skew**: default 0  
  - **target black** / **target white**: lasciare ai default (0,0152 % e 100 %)[^src-sigmoid].

- Usa `local contrast` (modalità *local laplacian filter*) con una maschera sul soggetto: **detail** 0–500 % (default 125 %), **highlights**, **shadows** e **midtone range** (0,001–1, default 0,5) per enfatizzare la texture senza bruciare le luci[^src-bilat].

---

## Parametri chiave a confronto

| Effetto | Modulo chiave | Parametro | Valore tipico | Osservazione pratica |
|---------|----------------|------------|----------------|------------------------|
| **Orton** | `soften` | `size` | `34,55 %` | Esempio dal video (campo 0–100 %, default 50 %). Controlla a zoom 100 % se l'immagine appare appannata[^orton-video]. |
| **Orton** | `soften` | `brightness` | `+1,00 EV` | Esempio dal video (campo −2…+2 EV, default +0,33 EV). Se l'immagine appare lavata, riduci e aumenta `saturation`[^src-soften]. |
| **Dragan** | `blurs` | `blur radius` | `20 px` | Esempio dal video (campo 4–256 px, default 8). Troppo poco → nessun effetto[^src-blurs]. |

---

## Walkthrough da video tutorial

### Esempio: Orton con blur + composite (metodo alternativo)
*Da [The Orton effect in darktable](https://www.youtube.com/watch?v=OF7ZcDPQfeM) (03:30–07:40)*  
1. Duplica l’immagine → nella copia applica `blurs` con **blur radius = 20 px**, **blur type = gaussian**.  
2. Attiva `composite` sull’originale, trascina il duplicato e regola **opacity** a occhio.  
3. Aggiungi `sigmoid`: **contrast = 1.90**, **skew** e **target black/white** ai default[^orton-video].  
4. Usa `color balance rgb` per riscaldare le ombre: nella scheda *4 ways* i controlli delle ombre sono **luminance**, **hue** e **chroma**, non canali RGB. Scegli una tonalità calda e una chroma moderata a occhio[^src-cbrgb].  

### Esempio: Dragan con doppia maschera locale
*Da [The Dragan effect in darktable](https://www.youtube.com/watch?v=EuvG0lh8OB8) (04:20–08:15)*  
1. Duplica l’immagine → nella copia applica `blurs` (**radius = 21 px**) e inverti i toni (vedi sopra: `invert` non è adatto).  
2. Attiva `composite`, trascina il duplicato e regola **opacity**.  
3. Nell’originale, aggiungi `local contrast`: **mode = local laplacian filter**, **detail = 125 %** (è il default), **highlights = 50 %**, **shadows = 45 %**, **midtone range = 0,52** (valori dal video, tutti nel campo reale)[^src-bilat].  
4. Disegna una maschera a mano sul volto (forma irregolare), poi regola **feathering radius**, **blurring radius**, **mask contrast** e **mask opacity** (questi ultimi due sono mostrati in %)[^dragon-video].  
5. Infine, `color balance rgb`: **global vibrance** (−100…+100 %), **contrast** (−100…+100 %: un valore come 2,05 non è possibile), **contrast gray fulcrum** (default 18,45 %), **white fulcrum** (−16…+16 EV, default 0)[^src-cbrgb].

---

## Domande frequenti

### Problema: Il glow Orton appare "sporco" o con artefatti cromatici
Può accadere con un bilanciamento del bianco instabile o con saturazione eccessiva. Imposta prima `white balance` con la pipetta su un'area neutra e abbassa `saturation` in `soften` (campo 0–100 %, default 100 %)[^src-soften].  

### Problema: Il Dragan produce ombre "piatte" e prive di dettaglio
Una causa probabile è un `blur radius` troppo elevato o un `opacity` in `composite` troppo vicino a 100 %. Riduci il raggio e abbassa `opacity`; aggiungi poi `local contrast` con una maschera sulle zone d’ombra[^dragon-video].  

### Problema: L’effetto scompare dopo l’esportazione in JPEG
Se nei gradienti compare banding, ricorda che `composite` importa il duplicato a 8 bit: sposta `composite` dopo `output color profile`[^composite-manual]. Puoi anche usare `dither or posterize` per attenuare il banding[^dither-manual].  

---

## Consigli operativi

!!! tip "Workflow ottimale per entrambi"
    1. Lavora sempre su **copia duplicata**, mai sull’originale.  
    2. Usa **snapshot** per salvare stati intermedi (*Original*, *Orton base*, *Dragan full*).  
    3. Prima di esportare, verifica con `scopes` → `histogram` di non avere luci a clipping.

!!! warning "Cosa evitare assolutamente"
    - **Usare il modulo `invert` per invertire la copia (Dragan)**: è deprecato e pensato per i negativi raw[^src-invert].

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
[^src-soften]: darktable 5.6.2, `src/iop/soften.c` (`$MIN/$MAX/$DEFAULT`).
[^src-blurs]: darktable 5.6.2, `src/iop/blurs.c` (blur type lens/motion/gaussian; radius 4–256, default 8).
[^src-invert]: darktable 5.6.2, `src/iop/invert.c` (modulo deprecato: «please use the negadoctor module instead»).
[^src-sigmoid]: darktable 5.6.2, `src/iop/sigmoid.c` (contrast 1,5; skew 0; target black 0,0152 %; target white 100 %).
[^src-bilat]: darktable 5.6.2, `src/iop/bilat.c` (detail −1…4 mostrato come 0–500 %, default 125 %; midtone range 0,001–1, default 0,5).
[^src-agx]: darktable 5.6.2, `src/iop/agx.c` (contrast 0,1–10, default 3,0; blue attenuation 0–0,99).
[^manuale-agx]: darktable 5.6 user manual, *agx* e *sigmoid*, sezione primaries (attenuation).
[^src-vignette]: darktable 5.6.2, `src/iop/vignette.c` (brightness −1…1, default −0,5; fall-off start 0–200 %, default 80 %; fall-off radius 0–200 %, default 50 %).
[^src-cbrgb]: darktable 5.6.2, `src/iop/colorbalancergb.c` (shadows luminance/chroma/hue; vibrance e contrast −100…+100 %; grey fulcrum 18,45 %; white fulcrum ±16 EV).
[^soften-manual]: darktable User Manual v4.8, *soften module*, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/soften/
[^composite-manual]: darktable 5.6 user manual, *composite* (§ 8.2.20); https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/composite/
[^maxpayne]: darktable.fr, *Style Red Max Payne Effect*, 2016. URL: https://darktable.fr/posts/2016/03/style-red-max-payne-effect/
[^lomos]: darktable.fr, *Style Lomo's Effect*, 2016. URL: https://darktable.fr/posts/2016/04/style-lomos-effect/
[^dither-manual]: darktable User Manual v4.8, *dither or posterize module*, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/dither-or-posterize/
[^color-balance-rgb-manual]: darktable User Manual v4.8, *color balance rgb module*, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-balance-rgb/
[^performance-tips]: darktable User Manual v4.8, *Performance tuning guide*, https://docs.darktable.org/usermanual/development/en/preferences-settings/performance/
