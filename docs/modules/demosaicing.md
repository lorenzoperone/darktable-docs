# Demosaicizzazione (demosaic)

Il modulo **demosaicing** è un modulo tecnico obbligatorio, tra i primi, nella pipeline di elaborazione RAW di darktable. Ricostruisce l’intero spazio colore RGB da un singolo canale per pixel (disposto secondo il pattern del filtro Bayer o X-Trans), trasformando i dati grezzi del sensore in un’immagine visualizzabile con informazioni complete su rosso, verde e blu per ogni punto. È fondamentale per la qualità finale della nitidezza, della risoluzione cromatica e della gestione del rumore: la scelta dell’algoritmo incide soprattutto sui dettagli più fini e sui bordi colorati[^manual-demosaic][^dt38-demosaic].

!!! info "Demosaicing è obbligatorio e non disabilitabile"
    Il modulo `demosaic` è marcato come obbligatorio (*mandatory*): non può essere disattivato, ma i suoi controlli (algoritmo, capture sharpen, ecc.) restano modificabili. Senza di esso, i dati RAW rimangono una matrice di intensità monocromatiche e non possono essere interpretati come immagine RGB. Non è possibile saltarlo né bypassarlo[^pipeline-beginner].

## Panoramica

Il demosaicing opera dopo `raw black/white point`, `white balance` e `highlight reconstruction`, e prima di `input color profile` e di tutti i moduli creativi. Nella *pixelpipe* lavora sui dati lineari più grezzi disponibili[^manual-demosaic]. Il suo compito primario è:

1. **Interpolare i valori mancanti** per ogni pixel (es. un pixel verde deve stimare i valori di rosso e blu adiacenti);
2. **Limitare gli artefatti tipici dell’interpolazione** (pattern «maze», moiré, bordi colorati): quanto bene ci riesce dipende dall’algoritmo scelto;
3. **Preservare la nitidezza fine** senza introdurre aliasing o bordi frastagliati;
4. **Fornire una base stabile** per i moduli successivi, in particolare per il `capture sharpen` integrato[^dt38-demosaic].

A differenza di Lightroom — dove il demosaicing è completamente opaco — darktable espone tre livelli di controllo:  
- **Algoritmo principale** (scelta tra RCD, AMaZE, Markesteijn, ecc.);  
- **Smoothing cromatico** (per ridurre il rumore cromatico senza appiattire i dettagli);  
- **Capture sharpen** (nitidezza eseguita dentro il modulo `demosaic`, perché parte dell’algoritmo richiede i dati CFA grezzi; la nitidezza vera e propria agisce sui dati RGB già demosaicizzati)[^manual-demosaic].

## Flusso di lavoro consigliato

Il flusso ottimale per il demosaicing segue rigorosamente l’ordine fisico della pipeline scene-referred[^pipeline-beginner]:

<svg class="pipe" viewBox="0 0 900 246" role="img" aria-label="1. Punto nero/bianco RAW (fisso) → 2. Bilanciamento del bianco → 3. Demosaicizzazione (algoritmo + capture sharpen) → 4. Esposizione (grigio medio) → 5. Profilo input"><defs><marker id="pa-demosaicing1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="144.0" y="57.4" text-anchor="middle">1. Punto nero/bianco</text><text class="pipe-m" x="144.0" y="77.4" text-anchor="middle">RAW (fisso)</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="450.0" y="57.4" text-anchor="middle">2. Bilanciamento</text><text class="pipe-m" x="450.0" y="77.4" text-anchor="middle">del bianco</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Demosaicizzazione</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">(algoritmo + capture</text><text class="pipe-m" x="756.0" y="87.4" text-anchor="middle">sharpen)</text><rect class="pipe-box" x="163.0" y="150" width="268.0" height="86" rx="10"/><text class="pipe-t" x="297.0" y="187.4" text-anchor="middle">4. Esposizione</text><text class="pipe-m" x="297.0" y="207.4" text-anchor="middle">(grigio medio)</text><rect class="pipe-box" x="469.0" y="150" width="268.0" height="86" rx="10"/><text class="pipe-t" x="603.0" y="197.4" text-anchor="middle">5. Profilo input</text><path class="pipe-arr" d="M278.0 63.0H314.0" marker-end="url(#pa-demosaicing1)"/><path class="pipe-arr" d="M584.0 63.0H620.0" marker-end="url(#pa-demosaicing1)"/><path class="pipe-arr" d="M756.0 116.0V133.0H297.0V148.0" marker-end="url(#pa-demosaicing1)"/><path class="pipe-arr" d="M431.0 193.0H467.0" marker-end="url(#pa-demosaicing1)"/></svg>

!!! tip "Capture sharpen non è una nitidezza generica"
    Il `capture sharpen` integrato nel modulo `demosaic` serve a recuperare il micro-contrasto perso per sfocatura gaussiana (diffrazione, filtro anti-aliasing, obiettivo) e dà una base migliore ai moduli successivi. Il rumore del sensore tende comunque ad essere amplificato: il controllo `contrast sensitivity` serve proprio a escludere le zone piatte o rumorose[^manual-demosaic].

### Passo 1: Scelta dell’algoritmo

Sui sensori Bayer **RCD** è l’algoritmo predefinito: offre prestazioni simili a PPG (l’ex default) con risultati migliori[^manual-demosaic].  
Sui sensori X-Trans il default è **Markesteijn 1-pass**; **Markesteijn 3-pass** dà una qualità leggermente migliore a costo di un’elaborazione molto più lenta[^manual-demosaic].

| Algoritmo | Sensore | Raccomandato per |
|-----------|----------|-------------------|
| **RCD** | Bayer | Uso generale: default, buona ricostruzione delle alte frequenze |
| **AMaZE** | Bayer | Massimo dettaglio ad alta frequenza, ma più incline a overshoot cromatici di RCD e di gran lunga il più lento |
| **LMMSE** | Bayer | Immagini ad alto ISO e rumorose, o con moiré presente con altri algoritmi |
| **Markesteijn 1-pass** / **3-pass** | X-Trans | Default X-Trans (1-pass); 3-pass leggermente migliore ma molto più lento |
| **PPG** | Bayer | Ex default, veloce ma generalmente superato dagli altri; utile per compatibilità con vecchi preset |
| **VNG4** | Bayer | Contenuti a bassa frequenza (cielo, neve), stabile sui pattern «maze»; non più raccomandato per la maggior parte delle immagini |

### Passo 2: Attivazione del Capture Sharpen

Il `capture sharpen` è un’ottimizzazione critica per la nitidezza intrinseca, applicata direttamente sulle bande di colore interpolate. È disponibile per sensori Bayer, X-Trans e monocromatici[^manual-demosaic].

- **Abilita**: checkbox `capture_sharpen` (default: disabilitato)  
- **Iterations**: l’effetto cresce con le iterazioni (range: **1–25**, default: **8**; per la maggior parte delle immagini 8 basta)  
- **Radius**: sigma dei kernel gaussiani (range: **0.0–1.5 px**; default 0, cioè calcolato automaticamente dai dati del sensore; su sensori moderni, buon obiettivo e buon demosaicer il valore tipico è tra 0.5 e 0.8)  
- **Contrast sensitivity**: limita la nitidezza alle zone ritenute sicure rispetto al rumore (range: **0.0–1.0**, default: **0.40**)  
- **Corner boost**: raggio maggiore negli angoli, dove gli obiettivi sono meno nitidi (range: **0.0–1.5 px**, default: **0.0**; compare lo slider aggiuntivo `sharp center`)  

!!! warning "Non esagerare con il radius"
    Non aumentare manualmente il `radius` molto oltre il valore calcolato automaticamente: si arriva presto ad artefatti da alone (*halo*), soprattutto con molte iterazioni[^manual-demosaic].

## Parametri principali

| Parametro | Range | Default | Descrizione |
|-----------|--------|---------|-------------|
| **Method** | Bayer: PPG, AMaZE, VNG4, RCD, LMMSE (e varianti dual); X-Trans: VNG, Markesteijn 1-pass/3-pass, frequency domain chroma | RCD (Bayer) / Markesteijn 1-pass (X-Trans) | Algoritmo di interpolazione principale[^manual-demosaic]. |
| **Color smoothing** | disabled, once, twice, three/four/five times | disabled | Passaggi aggiuntivi di smoothing del colore. Abilitare solo se si osservano false colori[^manual-demosaic]. |
| **Capture sharpen** | on/off | off | Abilita la nitidezza integrata durante la demosaicing[^dragan-effect]. |
| **Iterations** | 1–25 | 8 | Più iterazioni = effetto più forte[^manual-demosaic]. |
| **Radius** | 0.0–1.5 px | 0 (auto) | Sigma dei kernel gaussiani. Valori troppo alti causano aloni[^manual-demosaic]. |
| **Contrast sensitivity** | 0.0–1.0 | 0.40 | Immagini molto rumorose richiedono valori maggiori; con poco rumore si può abbassare[^manual-demosaic]. |
| **Corner boost** | 0.0–1.5 px | 0.0 | Raggio extra negli angoli dell’immagine[^manual-demosaic]. |

## Algoritmi avanzati e casi d’uso

### Markesteijn: l’algoritmo per sensori X-Trans

Markesteijn 1-pass è l’algoritmo predefinito per i sensori X-Trans (Fujifilm) e produce risultati abbastanza buoni; la variante 3-pass dà una qualità leggermente migliore a costo di un’elaborazione molto più lenta. VNG è talvolta più veloce di Markesteijn 1-pass, ma è soggetto ad artefatti[^manual-demosaic]. Sui sensori Bayer questi algoritmi non sono disponibili: lì si usano RCD, AMaZE, LMMSE e gli altri.

### AMaZE: massimo dettaglio, più lento

AMaZE e RCD ricostruiscono meglio le alte frequenze (dettagli fini, bordi, stelle) ma possono avere overshoot cromatici o rumore aggiunto nelle zone a basso contrasto. AMaZE mantiene spesso più dettaglio ad alta frequenza, ma è anche più incline di RCD agli overshoot cromatici, e di gran lunga il più lento fra gli algoritmi[^manual-demosaic].

### Dual demosaic: combinazione intelligente per zone eterogenee

darktable supporta algoritmi duali come **RCD + VNG4**, che applicano due metodi distinti e li fondono in base alla struttura locale dell’immagine[^manual-demosaic]. Questo approccio è particolarmente utile per immagini con aree ad alta frequenza (es. dettagli di tessuto, foglie) e aree a bassa frequenza (cielo uniforme, pareti lisce).

- Il primo algoritmo (es. `RCD`) elabora i dettagli fini;  
- Il secondo (es. `VNG4`) gestisce le zone omogenee con minor rumore cromatico;  
- La fusione avviene tramite una **maschera di blending** calcolata dalla varianza locale (gaussian-blurred luminance mask)[^manual-demosaic];  
- Il parametro `dual threshold` (range 0.0–1.0, default 0.2) regola la sensibilità: valori più bassi favoriscono l’algoritmo ad alta frequenza, valori più alti quello a bassa frequenza (VNG4). Il pulsante `display blending mask` mostra la maschera: più un pixel è luminoso, più l’output viene dall’algoritmo ad alta frequenza[^manual-demosaic].

### LMMSE: per immagini ad alto ISO con moiré preesistente

L’algoritmo **LMMSE (Linear Minimum Mean Square Error)** è progettato per immagini ad alto ISO caratterizzate da rumore strutturato o moiré già presente nei dati RAW[^manual-demosaic]. Rispetto a RCD e AMaZE, LMMSE è più adatto alle immagini rumorose, dove quei due tendono a produrre overshoot, e può aiutare con le immagini che mostrano moiré con altri algoritmi.

- Ha il controllo `LMMSE refine`, un menu con cinque opzioni (*basic*, *median* [default], *3x median*, *refine & medians*, *2x refine + medians*): i passaggi *median* mediano l’output, quelli *refine* ricalcolano i canali rosso e blu. Funzionano bene sul rumore di luminanza, ma possono peggiorare la qualità su immagini con forte rumore cromatico[^manual-demosaic].

## Walkthrough da video tutorial

### Esempio: Setup RCD + capture_sharpen per ritratto in studio  
*Da [The Dragan effect in darktable](https://www.youtube.com/watch?v=EuvG0lh8OB8&t=110) (min 1:50)*  
1. Seleziona `Method = RCD` nel modulo `demosaic`;  
2. Abilita `capture_sharpen`;  
3. Lascia `Iterations = 8` (default) e usa il `Radius` calcolato automaticamente (pulsante accanto allo slider), regolando `Contrast sensitivity` solo se serve;  
4. Disattiva `color_smoothing` (non necessario su ISO 200–400);  
5. Verifica il risultato zoomando al 100% su occhi e capelli: nessun fringing rosso/ciano, dettagli dei peli ben definiti[^dragan-effect].

### Esempio: Markesteijn 1-pass per macro notturna (sensori X-Trans)  
*Da [darktable 3.8 What is new?](https://www.youtube.com/watch?v=5smugZ5pXN0&t=240) (min 4:00)*  
1. Imposta `Method = Markesteijn 1-pass`;  
2. Abilita `capture_sharpen`;  
3. Parti da `Iterations = 8` e dal `Radius` automatico, aumentando `Contrast sensitivity` se l’immagine è molto rumorosa;  
4. Attiva `color_smoothing` solo se si osservano falsi colori sul bordo di petali o ali d’insetto;  
5. Usa il pulsante di visualizzazione accanto a `Contrast sensitivity` per vedere in quali zone viene applicata la nitidezza[^manual-demosaic].

## Domande frequenti

### Problema: Comparsa di false colori (fringing rosso/ciano) su bordi contrastati  
Attiva `color_smoothing` e prova un altro algoritmo (su sensori Bayer, ad esempio `LMMSE` o `VNG4`, più stabili sui pattern problematici; su X-Trans, `Markesteijn 3-pass`). `match greens` riguarda solo alcuni sensori datati[^manual-demosaic].

### Problema: Immagine “troppo morbida” nonostante capture_sharpen abilitato  
Verifica che `capture_sharpen` sia attivo e che il `Radius` non sia troppo basso rispetto al valore calcolato automaticamente (pulsante accanto allo slider; il calcolo funziona meglio con l’immagine intera e non ritagliata)[^manual-demosaic].

### Problema: Alto consumo CPU e rallentamenti durante l’anteprima  
Disabilita `color_smoothing` e, se necessario, passa a un algoritmo più veloce (PPG è veloce ma generalmente peggiore). Su hardware limitato, evita `AMaZE` (il più lento)[^manual-demosaic].

## Consigli operativi

!!! tip "Verifica il risultato con zoom 100%"
    Per valutare la qualità del demosaicing, zooma al 100% (`Alt+1` o il menu di zoom del modulo *navigation*) e osserva i bordi: cerca falsi colori (fringing rosso/ciano) e bordi instabili. Se compaiono alone cromatici, prova a abilitare `color_smoothing` o passa a un altro algoritmo (su X-Trans, Markesteijn 3-pass)[^manual-demosaic].

!!! warning "Non combinare capture_sharpen con altri moduli di nitidezza"
    Evita di usare contemporaneamente `capture_sharpen`, `sharpen`, `diffuse or sharpen` e `local contrast`. Questo crea una cascata di effetti cumulativi che distruggono la struttura naturale dell’immagine. Usa `capture_sharpen` *una sola volta*, all’inizio della pipeline[^dragan-effect].

### Ottimizzazione per prestazioni

Su hardware limitato (es. Mac Mini M4 Pro con GPU integrata), RCD garantisce il miglior rapporto velocità/qualità. Se l’elaborazione è lenta:
- Disabilita `color_smoothing` (è costoso);
- Usa `PPG` solo per test rapidi o anteprime[^mac-mini-m4-pro].

### Preset built-in del modulo demosaic

Il modulo `demosaic` non ha preset di fabbrica. Il manuale suggerisce di creare preset propri, tenendo presenti queste regole[^manual-demosaic]:

- un preset ad applicazione automatica limitato a una specifica fotocamera è sempre sicuro;
- se un preset creato su un sensore diverso viene applicato a un’immagine con un altro sensore, l’algoritmo viene tradotto: i sensori Bayer ricadono su RCD, gli X-Trans su Markesteijn;
- per il capture sharpen, imposta `radius` (o `contrast sensitivity`) a zero prima di salvare il preset: sulle altre immagini i valori verranno ricalcolati automaticamente;
- il capture sharpen non è attivo di default; conviene lasciare `iterations` a 8, e di norma è sicuro applicarlo automaticamente a immagini sotto ISO 1000 (fino a ISO 3200 con un buon sensore a basso rumore).

## Riferimenti visuali

![Interfaccia del modulo demosaic (Demosaicizzazione) in darktable](../images/ui-demosaicing.png)
*Il modulo «demosaic» (Demosaicizzazione) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- [darktable User Manual — Demosaic](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/demosaic/) — Documentazione ufficiale completa[^manual-demosaic]  
- [darktable 3.8 What is new? — Video tutorial (min 4:00)](https://www.youtube.com/watch?v=5smugZ5pXN0&t=240) — Introduzione a LMMSE e Markesteijn[^dt38-demosaic]  
- [The Dragan effect in darktable — Video tutorial (min 1:50)](https://www.youtube.com/watch?v=EuvG0lh8OB8&t=110) — Dimostrazione pratica di `capture_sharpen` con parametri reali[^dragan-effect]  
- [Darktable Scene referred recap — Video tutorial (min 2:00)](https://www.youtube.com/watch?v=Qu_rTTd0mgQ&t=120) — Posizionamento del modulo nella pixelpipe[^pipeline-beginner]

## Fonti

[^manual-demosaic]: darktable user manual - demosaic, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/demosaic/
[^dt38-demosaic]: [ENG] darktable 3.8 What is new?, https://www.youtube.com/watch?v=5smugZ5pXN0&t=240
[^pipeline-beginner]: [ENG] The darktable pipeline for beginners, https://www.youtube.com/watch?v=1nPW6WPhhTo&t=90
[^dragan-effect]: [ENG] The Dragan effect in darktable, https://www.youtube.com/watch?v=EuvG0lh8OB8&t=110
[^mac-mini-m4-pro]: [ENG] darktable with the new Mac mini m4 pro, https://www.youtube.com/watch?v=Aqu3ULnYugw
