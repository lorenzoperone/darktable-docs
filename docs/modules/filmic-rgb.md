# Filmic RGB

darktable offre tre tone mapper scene-referred. **Usane solo uno alla volta.**[^manual-filmic][^manual-agx][^manual-sigmoid]

## Confronto rapido

| | AgX | Sigmoid | Filmic RGB |
|---|-----|---------|------------|
| **Complessita'** | Media | Bassa | Alta |
| **Controllo** | Buono | Minimo | Massimo (controllo diretto su punti nero e bianco della scena)[^manual-filmic] |

> Per un confronto approfondito: *discuss.pixls.us — Filmic vs Sigmoid vs AgX: some thoughts*[^pixls-compare] | Copie locali in `processed/discuss-pixls/`

## AgX

Tone mapper con gestione del colore avanzata (le *primarie*), per un aspetto naturale simile alla pellicola.[^manual-agx]

### Parametri chiave

| Parametro | Funzione | Default |
|-----------|----------|---------|
| **Contrast** | Pendenza della curva al pivot | 3.00 |
| **Pivot exposure** | Punto di max contrasto | Usare pipetta[^agx-guide] |
| **Shoulder power** | Compressione alte luci | |
| **Toe power** | Compressione ombre | |
| **Preserve hue** | Ripristino parziale delle tonalita' di input | 60%[^manual-agx] |
| **Primaries** | Gestione gamut | Solo per problemi di gamut[^agx-guide] |

!!! warning "Da non toccare"
    **Dynamic range scaling** (solo margine di sicurezza per i picker), **white/black target** (effetto sbiadito), **parametri curva avanzati** (se shoulder/toe bastano).[^agx-guide]

## Sigmoid

Pochi parametri, transizione fluida verso il bianco. Toni pelle naturali «out of the box».[^manual-sigmoid]

| Parametro | Funzione |
|-----------|----------|
| **Contrast** | Contrasto globale |
| **Skewness** | Bilanciamento luci/ombre |
| **Per-channel** | Modalita' per canale |

!!! tip "Per i tramonti"
    Ridurre **'preserve hue'** in Sigmoid per prevenire falsi colori nelle scene di tramonto.[^landscape]

## Filmic RGB

Cinque schede (Scene, Reconstruct, Look, Display, Options) per controllo granulare.[^manual-filmic]

| Pannello | Parametri chiave |
|----------|-----------------|
| **Scene** | White/black relative exposure (usare pipetta) |
| **Reconstruct** | Ricostruzione delle alte luci (piccole sorgenti di luce) |
| **Look** | Curva S (contrast), linear region (zona dei toni medi, ex *latitude*) |
| **Display** | Target black/white luminance |
| **Options** | Color science (v3-v7), contrast in highlights/shadows, ricostruzione di qualita', rumore |

!!! danger "Curva negativa"
    Nel grafico *look only* una sezione arancione in basso o in alto significa che la spline supera i limiti del display; un punto rosso, che la regione lineare e' spinta troppo verso l'alto o il basso; un punto a semicerchio, che il contrasto e' troppo basso per il range dinamico. In ogni caso filmic rgb corregge internamente i parametri, ma il risultato non corrisponde piu' a cio' che suggeriscono gli slider.[^manual-filmic]

---

## Filmic RGB: Panoramica tecnica e workflow completo

Filmic RGB è il modulo di tone mapping più potente e flessibile di darktable, progettato per mappare la gamma dinamica della scena (illimitata in EV) su quella del display (limitata a 0–100%). È derivato dal modulo omonimo di Blender 3D ed è specificamente ottimizzato per immagini RAW ad alta dinamica[^manual-filmic]. A differenza di moduli display-referred come *base curve*, Filmic opera in spazio scene-referred, preservando la relazione fisica tra luminanza reale e valori pixel — fondamentale per una post-produzione coerente e riproducibile[^manual-filmic].

Il suo design si basa sul principio che ogni fotografia rappresenta una “scena” con un proprio intervallo di esposizione (da nero profondo a sole diretto), e che tale intervallo deve essere compresso in modo intelligente, non lineare, per adattarsi al monitor senza perdere dettagli o saturazione. Il modulo non è solo un “compressore di contrasto”: è un sistema integrato di gestione della gamma dinamica, ricostruzione delle alte luci, bilanciamento cromatico e protezione dei mezzi toni[^manual-filmic].

Filmic RGB è strutturato in **cinque schede** (non tre):  
- `Scene` → definisce i limiti fisici della scena (bianco/nero/grigio medio);  
- `Reconstruct` → recupera le aree sovraesposte (clipped) con algoritmi avanzati;  
- `Look` → applica la curva artistica (S-shaped) e controlla contrasto/latitudine/saturazione;  
- `Display` → imposta i livelli di output per il display (bianco/nero finali);  
- `Options` → gestisce modalità avanzate (color science, contrast in highlights/shadows, ricostruzione di qualità, rumore)[^manual-filmic].

La sua attivazione richiede un flusso di lavoro ben definito: prima si prepara l’immagine (ETTR, white balance, denoise), poi si regola *exposure* per centrare i mezzi toni, infine si applica Filmic per mappare la gamma dinamica[^manual-filmic]. Non è un sostituto dell’esposizione: è il passo successivo, dove la “traduzione” da scena a schermo avviene con precisione scientifica.

### Prerequisiti obbligatori per risultati ottimali

Prima di usare Filmic RGB, è essenziale soddisfare questi prerequisiti tecnici[^manual-filmic]:

- **Expose To The Right (ETTR)**: esporre il più possibile a destra sull’istogramma in-camera, senza clipping nei canali. Questo massimizza l’SNR e riduce il rumore nelle ombre[^manual-filmic].  
- **White balance corretto**: Filmic usa misure di luminanza RGB per calcolare il grigio medio; un bilanciamento errato genera errori sistematici nella mappatura tonale[^manual-filmic].  
- **Denoising preliminare**: se l’immagine è molto rumorosa, applicare *denoise (profiled)* prima di Filmic, perché il rumore può falsare le letture del nero e compromettere la stima della gamma dinamica[^manual-filmic].  
- **Un solo tone mapper**: di norma si abilita un solo tone mapper per immagine (filmic rgb, sigmoid o AgX)[^manual-filmic].

!!! info "Perché ETTR è cruciale?"
    Il modulo funziona al meglio su immagini che usano tutta la gamma dinamica del sensore: in camera, esponi il più chiaro che le alte luci permettono (*expose to the right*). Qualche clipping è accettabile (ad esempio sui riflessi speculari), ma i dati clippati sono persi e si possono solo approssimare con la scheda *reconstruct*. Nota: la gamma dinamica mostrata in filmic rgb (EV bianco meno EV nero) non è la gamma dinamica misurata del sensore, ma descrive solo la codifica dei pixel[^manual-filmic].

---

## Flusso di lavoro operativo consigliato

Un workflow efficace con Filmic RGB segue questa sequenza rigorosa, in ordine di esecuzione:

1. **Modalità Lighttable**: selezionare l’immagine RAW e verificare che sia stata scattata in condizioni ETTR (istogramma in-camera spinto a destra, senza picchi sul bordo destro).  
2. **Darkroom → Esposizione**: regolare `exposure` fino a far apparire i mezzi toni chiari e definiti. Ignorare momentaneamente i clipping: saranno gestiti da Filmic. Se necessario, correggere il `black level correction` per evitare valori negativi nei neri (comune su Canon)[^manual-filmic].  
3. **Darkroom → Bilanciamento del bianco**: usare la pipetta su una zona neutra (grigio, cemento, pietra) o caricare un preset calibrato.  
4. **Darkroom → Denoise (se necessario)**: applicare *denoise (profiled)* se l’immagine è rumorosa, perché la misura del nero con la pipetta è molto sensibile al rumore.  
5. **Darkroom → Filmic RGB**:  
   - Attivare la scheda `Scene`, usare la pipetta su una zona bianca pura (nuvola, carta, cielo chiaro) per impostare `white relative exposure`;  
   - Usare la pipetta su una zona nera pura (ombra profonda, tessuto scuro) per impostare `black relative exposure`;  
   - Passare a `Reconstruct`: abilitare `enable highlight reconstruction` (se serve: è pensata per piccole sorgenti di luce) e regolare `threshold` e `transition`;  
   - Passare a `Look`: regolare `contrast`, `linear region` (ex `latitude`: allargala finché il grafico avvisa, poi riduci) e `shadows ↔ highlights balance` per modellare la curva;  
   - Verificare `Display`: di norma `target white luminance` (default 100%) e `target black luminance` (default: il valore non nullo più basso codificabile dallo spazio di uscita) non vanno cambiati[^manual-filmic];  
   - In `Options`: di norma lasciare i default (color science v7, `contrast in highlights` e `contrast in shadows` su *hard*); `preserve chrominance` esiste solo nelle versioni v3–v6[^manual-filmic].  

6. **Post-Filmic**: aggiungere *local contrast* per compensare la compressione locale della curva, e *color balance rgb* per regolare la saturazione finale[^manual-filmic].



---

## Parametri dettagliati per Filmic RGB (darktable 5.4+)

Ogni parametro ha un campo di azione definito, valori di default e implicazioni tecniche precise. I valori numerici qui riportati derivano dal codice sorgente di darktable 5.6.2 (range: valori ammessi dall’interfaccia con click destro; gli slider mostrano solitamente un intervallo «soft» più ristretto)[^manual-filmic][^filmic-541].

### Scheda `Scene`

| Parametro | Descrizione | Range | Default | Note |
|-----------|-------------|-------|---------|------|
| **White relative exposure** | Numero di stop EV tra il grigio medio della scena e la luminanza da mappare al bianco del display; tutto ciò che è più luminoso viene clippato. Letto con pipetta (massimo RGB nell'area). | 0.1 a 16 EV (slider: 2 a 8 EV) | +4.00 EV | Con il flusso scene-referred il default viene adattato all'esposizione dell'immagine[^manual-filmic]. |
| **Black relative exposure** | Numero di stop EV tra il grigio medio e la luminanza da mappare al nero del display. Letto con pipetta (minimo RGB nell'area). | −16 a −0.1 EV (slider: −14 a −3 EV) | −8.00 EV | Un valore di −16 EV dalla pipetta significa che la misura è fallita e va impostato a mano[^manual-filmic]. |
| **Dynamic range scaling** | Riduce o allarga simmetricamente il range dinamico rilevato e i parametri correnti. | −50% a +200% | 0% | Serve quando nella scena non ci sono veri bianchi e neri: con i picker di bianco e nero, regola i valori correnti di white e black relative exposure[^manual-filmic]. |
| **Auto tune levels** | Picker che imposta insieme white e black relative exposure, usando massimo e minimo della regione disegnata. | picker | -- | Dà buoni risultati nei paesaggi ma di solito fallisce per ritratti e interni[^manual-filmic]. |

### Scheda `Reconstruct`

| Parametro | Descrizione | Range | Default | Note |
|-----------|-------------|-------|---------|------|
| **Enable highlight reconstruction** | Abilita la ricostruzione delle alte luci. | on/off | off | Disattivata di default per prestazioni; si attiva automaticamente quando si regolano threshold o transition. Pensata per piccole sorgenti di luce (una lampadina, il sole nell'inquadratura), non per recuperare ampie aree clippate[^manual-filmic]. |
| **Threshold** | I pixel più luminosi di questa soglia vengono trattati dalla ricostruzione. Unità: EV relativi al punto bianco impostato nella scheda *scene*. | −6.0 a +6.0 EV | 0.00 EV | Attiva *display highlight reconstruction mask* e regola finché le aree da ricostruire appaiono bianche[^manual-filmic]. |
| **Transition** | Ammorbidisce la transizione tra pixel clippati e validi: verso destra la maschera è più sfocata, verso sinistra più netta. | 0.25 a 6.0 EV | 3.00 EV | -- |
| **Structure ↔ texture** | Decide se l'algoritmo ricostruisce un gradiente di colore liscio (structure) o texture dal dettaglio nei pixel non clippati (texture). | −100% a +100% | 0% | Dove tutti e tre i canali sono clippati muovi a sinistra; dove ne mancano solo uno o due, a destra[^manual-filmic]. |
| **Bloom ↔ reconstruct** | Ricostruisce dettaglio nitido (reconstruct) oppure applica una sfocatura che approssima il bloom della pellicola (bloom). | −100% a +100% | 100% (massima nitidezza) | Verso sinistra aggiunge sfocatura, tende a scurire le luci e può renderle più colorate[^manual-filmic]. |
| **Gray ↔ colorful details** | Recupera alte luci monocromatiche (gray) o colorate. | −100% a +100% | 100% | Desaturare aiuta se compaiono magenta o colori fuori gamut[^manual-filmic]. |

### Scheda `Look`

| Parametro | Descrizione | Range | Default | Note |
|-----------|-------------|-------|---------|------|
| **Contrast** | Pendenza della parte lineare centrale della curva S; influenza soprattutto i mezzi toni. | 0 a 5 (slider: 0.5 a 3.0) | 1.0 | Più è ampio il range dinamico della scena, più contrasto serve. Un valore di 1 disattiva quasi del tutto la curva a S[^manual-filmic]. |
| **Linear region** (ex *latitude*) | Intervallo attorno al grigio medio mappato con la pendenza impostata da *contrast*, in % del range dinamico definito nella scheda *scene*. | 0.01% a 99% (slider: 0.1% a 90%) | 0.01% | Regola pratica: allargala il più possibile finché il grafico avvisa, poi riduci; allargandola troppo le estremità della curva vanno in overshoot[^manual-filmic]. |
| **Shadows ↔ highlights balance** | Sposta la regione lineare verso le ombre o verso le luci (di default è centrata sul range dinamico). | −50% a +50% | 0% | Utile se serve più spazio a un solo estremo[^manual-filmic]. |
| **Highlights saturation mix** (ex *extreme luminance saturation*) | Come avviene la transizione verso bianco/nero puri: valori positivi mantengono sature le luci (adatto ai cieli, con cautela sulla pelle), valori negativi le sbiancano. | −200% a +200% (slider: −50% a +50%) | 0% | In v7 è di fatto un controllo di sbiancamento delle luci, non una saturazione creativa[^manual-filmic]. |

### Scheda `Display`

| Parametro | Descrizione | Range | Default | Note |
|-----------|-------------|-------|---------|------|
| **Target white luminance** | Livello di bianco del mezzo di destinazione. | 0% a 1600% | 100% | Valori sotto 100% danno bianchi spenti, look «retro»[^manual-filmic]. |
| **Target black luminance** | Livello di nero del mezzo di destinazione. | 0% a 20% | circa 0.015% (il valore non nullo più basso codificabile dallo spazio di uscita) | Azzerarlo può far perdere dettaglio nelle ombre più profonde; alzarlo dà neri sbiaditi («retro») e rende più difficile trovare una spline liscia[^manual-filmic]. |

### Scheda `Options`

| Parametro | Descrizione | Range | Default | Note |
|-----------|-------------|-------|---------|------|
| **Color science** | Versione degli algoritmi: v3 (2019), v4 (2020), v5 (2021), v6 (2022), v7 (2023). | v3 – v7 | v7 per le nuove modifiche | Le immagini modificate con una versione precedente conservano quella versione[^manual-filmic]. |
| **Preserve chrominance** (solo v3–v6) | Norma con cui si dividono i canali RGB prima della curva: `no`, `max RGB`, `luminance Y`, `RGB power norm`, `RGB euclidean norm`. | dropdown | RGB power norm | In v7 è sostituito dallo slider *highlights saturation mix*[^manual-filmic]. |
| **Contrast in highlights / in shadows** | Curvatura dell'estremo della spline: `safe` non fa mai over/undershoot ma ha contrasto attenuato; `hard` comprime di più; `soft` comprime meno. | safe / soft / hard | hard | Tieni *hard* finché il grafico non mostra un problema; passa a *soft* se un estremo è troppo compresso, a *safe* se la spline continua a fare overshoot[^manual-filmic]. |

---

## Consigli operativi avanzati

### ✅ Per i tramonti e le albe
Le scene con forti gradienti di luce (sole basso, riflessi sull’acqua) sono le più impegnative per Filmic. Il manuale segnala che i colori fuori gamut, se clippati nella conversione verso lo spazio di uscita, non conservano né tonalità né luminanza: le alte luci tendono a spostarsi verso il giallo e a sembrare più scure dell’intorno. La soluzione è multi-livello:

- Da un tutorial: provare la **color science v5** (menu `Options → color science`), che secondo l’autore conserva meglio la componente gialla rispetto a v6/v7[^filmic-v5-tramonti]. Nota: `preserve chrominance` esiste solo nelle versioni v3–v6 (con `max RGB` che tende a scurire i blu, cieli compresi).  
- Nella scheda `Look`, regolare `highlights saturation mix`: valori positivi mantengono sature le luci (adatti ai cieli), negativi le sbiancano[^manual-filmic].  
- Nella scheda `Reconstruct`, regolare `transition` per una fusione naturale del sole[^filmic-v5-tramonti].  

### ✅ Per i ritratti con pelle chiara
Le zone di pelle illuminata (guance, fronte) sono soggette a clipping e desaturazione. Per mantenerle naturali:

- Nella scheda `Scene`, usare la pipetta su una zona di pelle chiara (non illuminata direttamente) per impostare il `white relative exposure`, non sul bianco degli occhi o dei denti[^filmic-portrait].  
- Nella scheda `Look`, impostare `latitude = 85–90%` e `shadows ↔ highlights balance = −0.15` per dare peso alle ombre sottili della pelle[^filmic-portrait].  
- Usare con cautela valori positivi di `highlights saturation mix` sui toni della pelle[^manual-filmic].  

### ✅ Per le immagini notturne (stelle, città illuminate)
Richiedono massima estensione della gamma dinamica e controllo del rumore:

- Nella scheda `Scene`, spingere `black relative exposure` verso valori molto negativi (lo slider arriva a −14 EV, con click destro fino a −16 EV) per preservare i neri profondi del cielo[^filmic-night].  
- Nella scheda `Reconstruct`, la ricostruzione serve per piccole sorgenti di luce (lampadine, sole): valuta se attivarla per le luci della città.  
- Nella scheda `Look`, aumentare `contrast` e restringere `linear region` per accentuare il contrasto tra stelle e cielo nero[^filmic-night].  
- Applicare *denoise (profiled)* **prima** di Filmic: il rumore del cielo notturno confonde la stima della gamma dinamica[^manual-filmic].  

### ⚠️ Errori comuni da evitare

- **Usare Filmic come sostituto dell’esposizione**: Filmic non recupera informazioni perse. Se il sensore ha clipato, la ricostruzione è un’approssimazione. Regolare `exposure` prima[^manual-filmic].  
- **Modificare `target white/black luminance` in `Display`**: sono parametri che raramente vanno cambiati; i default sono corretti per quasi tutti gli usi[^manual-filmic].  
- **Fidarsi ciecamente di `auto tune levels`**: dà buoni risultati nei paesaggi ma di solito fallisce per ritratti e interni; correggi poi a mano white e black relative exposure[^manual-filmic].  
- **Usare `preserve chrominance = no` (v3–v6) senza capire le conseguenze**: applica la curva a ogni canale indipendentemente, saturando le ombre e desaturando le luci; può aiutare con blu o rossi fuori gamut[^manual-filmic].  

---

### Esempio: Ricostruzione luci in paesaggio notturno  
*Da [ENG] Filmic & Sigmoid Part 4 (4KV9Ic-mPj0) (03:10–05:20)*  
1. Aprire immagine notturna di giostra con luci al neon (ISO 125, f/2.6, 1/2s)  
2. Nella scheda `Scene`, impostare `white relative exposure = +7.32 EV` (su luci più brillanti) e `black relative exposure = −7.10 EV` (su cielo scuro; valori dal video)  
3. Nella scheda `Reconstruct`, abilitare `enable highlight reconstruction` e regolare `threshold` e `transition` (nel video: +0.5 EV e 3.0 EV)  
4. Nella scheda `Look`, regolare `contrast`, `linear region` e `shadows ↔ highlights balance` a vista  
5. Verificare il grafico `look only` per eventuali avvisi (sezione arancione, punti rossi o a semicerchio)[^filmic-night]

### Esempio: Ricostruzione delle alte luci e controllo dei mezzitoni  
*Da Filmic RGB: The Heart of Post-Production on Darktable (xtzav1-AjV4) (04:15–06:00)*  
1. Apri la scheda *reconstruct* di Filmic RGB  
2. Regola `threshold` per scegliere da quale luminanza iniziare la ricostruzione e `transition` per sfumare il passaggio  
3. Attiva la visualizzazione della maschera di ricostruzione (*display highlight reconstruction mask*) per vedere l’area interessata[^tutorial-video-it]  
4. Filmic non ha una scheda di mascheratura: per regolare i mezzitoni con una maschera usa il *tone equalizer*, scheda *masking* (`smoothing diameter`, `edges refinement/feathering`, `mask exposure compensation`)

---

## Domande frequenti

### Problema: Immagine appare "piatta" dopo Filmic  
La compressione tonale di Filmic riduce il contrasto locale: questo è previsto. Compensare con `local contrast`, aggiungere saturazione in `color balance rgb` e rifinire la distribuzione tonale con `tone equalizer`[^manual-filmic].

### Problema: Colori "sbagliati" in ombre profonde  
Con `preserve chrominance = no` (v3–v6) la curva è applicata a ogni canale in modo indipendente e satura le ombre. Soluzione: usare un’altra norma (ad esempio `RGB power norm`) oppure, in v7, regolare `highlights saturation mix`; se compaiono avvisi nel grafico, segui l’ordine di risoluzione del manuale (verifica white/black relative exposure, riduci `linear region`/`contrast`, sposta con `balance`)[^manual-filmic].

### Problema: Clipping persistente nonostante `reconstruct highlights`  
Se `threshold` è troppo alto, le aree clippate non vengono trattate: abbassalo guardando la maschera (*display highlight reconstruction mask*) finché sono bianche. La ricostruzione è pensata per piccole sorgenti di luce, non per grandi aree clippate: Filmic non crea dati, li approssima[^manual-filmic].

---

## Riferimenti visuali

![Interfaccia del modulo filmic rgb in darktable](../images/ui-filmic-rgb.png)
*Il modulo «filmic rgb» nell'interfaccia di darktable (vista darkroom).*

## Risorse pratiche

- **Template di partenza per Filmic RGB (dt 5.4+)**:  
  ```text
  Scene: white = +4.5 EV, black = -7.5 EV, DR scaling = 0%  (valori indicativi da tutorial, da adattare)
  Reconstruct: solo se servono piccole sorgenti di luce  
  Look: contrast, linear region e balance a vista, guardando il grafico  
  Display: default  
  Options: color science v7, contrast in highlights/shadows = hard (default)  
  ```  
- **Verifica del clipping**: premere `O` per attivare la visualizzazione del clipping (aree rosse = R clip, gialle = R+G clip, bianche = tutti i canali)[^manual-filmic].  
- **Maschere per Filmic**: filmic non ha una scheda di mascheratura; per isolare le luci e regolarle separatamente usa la maschera di luminanza del *tone equalizer* (scheda *masking*)[^filmic-masking].  
- **Esportazione per web**: nessuna modifica a `Display` necessaria (target white luminance 100% di default)[^manual-filmic].  

---

## Fonti

[^manual-filmic]: *darktable User Manual — Filmic RGB*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/filmic-rgb/) | `processed/darktable-usermanual-en/usermanual-48-en-module-reference-processing-modules-filmic-rgb.md`
[^manual-agx]: *darktable User Manual — AgX*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/agx/)
[^manual-sigmoid]: *darktable User Manual — Sigmoid*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/sigmoid/) | `processed/darktable-usermanual-en/usermanual-48-en-module-reference/processing-modules-sigmoid.md`
[^agx-guide]: *[A guide to AGX in darktable](https://www.youtube.com/watch?v=iaZ2-QvOHyA)* -- A Dabble in Photography
[^landscape]: *[Landscape edit with AI](https://www.youtube.com/watch?v=OERXOFz9lEo)* -- A Dabble in Photography
[^pixls-compare]: *discuss.pixls.us — Filmic vs Sigmoid vs AgX* | `processed/discuss-pixls/`
[^filmic-541]: *darktable 5.4.1 release notes*, [github.com/darktable-org/darktable/releases/tag/release-5.4.1](https://github.com/darktable-org/darktable/releases/tag/release-5.4.1)
[^filmic-v5-tramonti]: *[ENG] Darktable Filmic v5](https://www.youtube.com/watch?v=K7ALyEU9fHY)* -- A Dabble in Photography
[^filmic-portrait]: *[ENG] How to make your images POP!](https://www.youtube.com/watch?v=PWyCbGHE3C0)* -- A Dabble in Photography
[^filmic-night]: *[ENG] Filmic & Sigmoid Part 4](https://www.youtube.com/watch?v=4KV9Ic-mPj0)* -- A Dabble in Photography
[^filmic-masking]: *darktable User Manual — Masking*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/masking/)
[^tutorial-video-it]: *Filmic RGB: The Heart of Post-Production on Darktable*, [YouTube](https://www.youtube.com/watch?v=xtzav1-AjV4) | `processed/tutorial-video-it/xtzav1-AjV4.md`
