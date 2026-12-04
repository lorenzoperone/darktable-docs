# Equalizzatore toni (tone equalizer)

Il Tone Equalizer opera nel dominio lineare utilizzando una **maschera guidata** che divide l'immagine in zone di luminanza. Il suo cuore è il filtro **EIGF** (Exposure-Independent Guided Filter) che sfuoca la maschera preservando i bordi, evitando aloni[^manual].

## Panoramica

Il Tone Equalizer è un modulo *dodge and burn* avanzato progettato per operare in spazio lineare RGB, sostituendo efficacemente combinazioni di moduli come *shadows and highlights*, *tone curve* e *zone system* (deprecato)[^dt48]. Funziona in sinergia con *filmic rgb*: insieme costituiscono il nucleo della pipeline *scene-referred*, permettendo una compressione dinamica precisa senza appiattire il contrasto locale[^dt48]. A differenza dei classici equalizzatori tonali, non modifica direttamente i pixel, ma agisce tramite una **maschera intermedia** — una versione sfocata e quantizzata dell’immagine stessa — che funge da “mappa di istruzioni” per dove applicare le correzioni di esposizione[^dt48].

Il flusso interno è: *input → guided mask generation → mask post-processing → exposure lookup → output*.

Il modulo è strutturato in tre schede complementari:
- **Simple**: interfaccia a 9 slider (da –8 EV a 0 EV), ideale per regolazioni rapide e intuitive.
- **Advanced**: curva tonale interattiva con 9 punti di controllo, sovrapposta all’istogramma della maschera, per precisione fine; qui si trovano anche `curve smoothing`, `mask exposure compensation` e `mask contrast compensation`[^dt48].
  Un triangolo di avviso giallo nel grafico segnala che l’istogramma della maschera esce dai punti di controllo (nelle alte luci a destra, nelle ombre a sinistra).
- **Masking**: controlli dedicati alla creazione, affinamento e bilanciamento della maschera stessa[^dt48].

## Flusso di lavoro

### 1. Preparazione della maschera (passo fondamentale)
Prima di qualsiasi regolazione tonale, è essenziale ottimizzare la maschera guidata. Una maschera mal configurata produce transizioni artificiali o effetti indesiderati (es. "halos" o "banding"). Il flusso consigliato è:

1. Passa alla scheda **«Masking»** per stimatore e filtro della maschera (i due compensatori di esposizione e contrasto si trovano invece nella scheda **«Advanced»**, al passo 5)
2. Imposta `luminance estimator` su **RGB euclidean norm** (valore predefinito, più robusto per immagini con illuminazione mista)[^dt48]
3. Scegli `preserve details` → **eigf** (default, garantisce uniformità di sfocatura tra ombre e luci)[^dt48]
4. Regola `smoothing diameter`:  
   - Per EIGF: **1–10%** della lunghezza del lato maggiore dell’immagine  
   - Valore tipico: **5%** (percentuale del lato maggiore dell’immagine: circa 150 px su un’immagine 2000×3000)[^dt48]  
5. Nella scheda **«Advanced»** usa i pulsanti bacchetta magica accanto a `mask exposure compensation` e `mask contrast compensation` per centrare e dilatare automaticamente l’istogramma della maschera[^dt54]  
6. Verifica la qualità della maschera cliccando su **«display exposure mask»**: la maschera deve mostrare transizioni morbide tra aree di diversa luminanza, senza granularità eccessiva né perdita di dettaglio nei bordi[^dt48]

!!! info "Perché centrare l’istogramma?"
    L’istogramma della maschera deve coprire il più possibile l’intero range di 9 EV (da –8 a +0 EV) per garantire che tutti i 9 punti di controllo della curva siano attivamente utilizzabili. Se l’istogramma è compresso in una sola zona (es. solo tra –4 e –2 EV), i punti esterni non avranno alcun effetto[^dt48].

### 2. Regolazione interattiva (core workflow)
La funzionalità più potente del Tone Equalizer:

1. Attiva il modulo, vai nel tab **«Avanzato»**
2. Porta il cursore sull'immagine, sopra un'area troppo scura
3. Rotella **verso l'alto** per schiarire, **verso il basso** per scurire
4. La curva si aggiorna automaticamente in tempo reale
5. Ripeti su aree troppo luminose

Durante questa operazione, il cursore mostra informazioni critiche:
- **Croce**: posizione esatta del pixel
- **Etichetta di testo**: intensità della maschera in quel punto, in EV (es. `–3.2 EV`); la tonalità del **cerchio esterno** indica la stessa intensità
- **Cerchio interno**: intensità modificata dopo applicazione della curva (più chiaro = schiarito, più scuro = scurito)
- **Arco sinistro**: entità della modifica (lunghezza proporzionale a ±EV applicati)[^dt48]

### 3. Affinamento manuale e combinazione con altri moduli
Dopo aver impostato le basi con l’interazione mouse:
- Passa alla scheda **«Simple»** per regolazioni globali rapide (es. sollevare tutti i mezzi toni di +0.3 EV)
- Usa **«Advanced»** per correggere transizioni: sposta `curve smoothing` a destra per rendere più graduali le transizioni tra i punti di controllo, ma oltre circa 0.6 la curva può diventare instabile (oscillazioni)[^dt48]
- Combina con *filmic rgb*: se *filmic* comprime le alte luci, usa *tone equalizer* per rilanciare specifiche zone (es. volti in controluce) senza riaprire il clipping[^nightsky]

### 4. Workflow da video tutorial: maschere parametriche e selezione cromatica
*Da [ENG] darktable masks Episode 4 (video-tutorials)*[^4z70D5zRAXw]
1. Attiva la scheda **«Advanced»**, espandi la sezione **«parametric mask»**
2. Seleziona lo spazio colore **JzCzhz**, poi il canale **Cz** (cromaticità) per isolare aree colorate
3. Usa i due triangoli inferiori per definire la *soglia minima* di cromaticità (es. `Cz = 0.25`) e i due superiori per la *massima* (`Cz = 0.75`)
4. Attiva **«toggle polarity»** per invertire la maschera e selezionare l’esterno delle aree colorate
5. Regola `feathering radius` a **8.0 px** per una transizione morbida tra area selezionata e non selezionata
6. Applica `boost factor` a **+0.4 EV** per aumentare la luminanza solo nelle zone con cromaticità compresa tra 0.25 e 0.75[^4z70D5zRAXw]

### 5. Workflow da video tutorial: correzione di sovraesposizione HDR
*Da [ENG] Darktable first steps EP04 (video-tutorials)*[^KABRMukapek]
1. Apri un’immagine e guarda l’istogramma della maschera (da –8 a 0 EV): se i toni si concentrano in una zona stretta, la maschera non copre tutto il range utile
2. Vai nella scheda **«Advanced»**, clicca la bacchetta magica su `mask exposure compensation` per centrare l’istogramma
3. Regola manualmente `mask exposure compensation` a **–0.8 EV** per spostare l’istogramma verso sinistra e includere i toni chiari
4. Aumenta `mask contrast compensation` (in EV; esempio dal video) per dilatare l’istogramma e migliorare la separazione tra cielo e nuvole
5. Nella scheda **«Advanced»**, abbassa il punto a **+0.0 EV** di –0.6 EV per recuperare il cielo, e alza quello a **–2.0 EV** di +0.4 EV per rafforzare i dettagli della lavanda
6. Se le transizioni sono brusche, sposta `curve smoothing` verso destra, restando sotto circa 0.6[^KABRMukapek]

## Parametri

| Parametro | Descrizione | Range / Default | Note |
|-----------|-------------|-----------------|------|
| **9 cursori per zona tonale** (*blacks*, *deep shadows*, *shadows*, *light shadows*, *mid-tones*, *dark highlights*, *highlights*, *whites*, *speculars*) | Correzione in EV per ciascuna delle nove zone della maschera, da –8 a 0 EV in passi di 1 EV | –2.00 a +2.00 EV / **0.00 EV** | Nomi, intervallo e default dai sorgenti 5.6.2 (`toneequal.c`); il manuale parla di «nove zone» da –8 a 0 EV[^dt48] |
| **Mask exposure compensation** | Sposta orizzontalmente l’istogramma della maschera | –16 a +16 EV (cursore –4…+4) / **0.00 EV** | Fondamentale dopo aver usato *exposure*: ricentra la maschera se l’immagine è stata globalmente schiarita/scurita[^dt54] |
| **Mask contrast compensation** | Dilata o comprime l’istogramma della maschera | –16 a +16 EV (cursore –2…+2) / **0.00 EV** | Dilata o comprime l'istogramma della maschera; usa la bacchetta magica per un primo valore[^dt48] |
| **Curve smoothing** | Interpolazione tra i punti di controllo della curva | –2,33 a +1,67 (cursore –1…+1) / **0.00** | A destra le transizioni sono più graduali, ma oltre circa 0.6 possono comparire oscillazioni; a sinistra la curva è più regolare ma i passaggi tonali più duri[^dt48] |
| **Filter diffusion** | Numero di iterazioni del filtro di sfocatura | 1–20 / **1** | Più iterazioni rendono la maschera più sfocata di un solo passaggio; il manuale non indica un fattore preciso[^dt48] |
| **Edges refinement/feathering** | Precisione nel seguire i bordi ad alto contrasto | 0,01–10000 (cursore 0,1–50) / **1.0** | Precisione con cui la maschera segue i bordi ad alto contrasto; valori bassi danno gradienti più morbidi ma possono produrre aloni[^dt48] |
| **Smoothing diameter** | Diametro della sfocatura della maschera | 0,01–100 % (cursore 1–45 %) / **5 %** | Dai sorgenti 5.6.2 (`toneequal.c`) |
| **Opacity** | Intensità complessiva dell’effetto | 0–100% / **100%** | Ridurre l’opacità è preferibile a modificare drasticamente la curva, per mantenere la forma della curva integra[^nightsky] |

## Consigli operativi

!!! tip "Opacità vs curva"
    Se l'effetto è troppo intenso, ridurre l'**opacità** invece di modificare drasticamente la curva (che tende ad appiattire il risultato). L’opacità controlla l’intensità complessiva dell’intero effetto, mantenendo la forma della curva integra[^nightsky].

!!! info "Direzione della curva"
    Pendenza verso il basso = piu' contrasto. Pendenza verso l'alto = meno contrasto. Una curva perfettamente orizzontale (tutti i punti a 0.00 EV) annulla ogni effetto[^nightsky].

!!! tip "Monitorare il bilancio globale"
    Quando combini Tone Equalizer e modulo Exposure, monitora costantemente il bilancio globale per evitare esposizioni indesiderate. Un aumento di +1.0 EV in *exposure* seguito da –0.8 EV su *midtones* in *tone equalizer* non equivale a +0.2 EV globale: la maschera può alterare il bilancio cromatico e la distribuzione tonale in modo non lineare[^nightsky].

!!! warning "Non toccare i singoli slider"
    Usa **sempre** l'interazione diretta sull'immagine. È più veloce e produce risultati migliori. I slider manuali sono utili solo per finissimi aggiustamenti post-interazione[^manual].

!!! tip "Evitare modifiche accidentali"
    Clicca sull'intestazione del modulo prima di zoomare per evitare la modifica accidentale dell'esposizione. Tenere premuto il tasto **‘a’** mentre si usa la rotellina del mouse disabilita temporaneamente il controllo tonale e abilita lo zoom/pan[^lowlight].

!!! info "Novità darktable 5.4"
    La compensazione maschera è ora direttamente accessibile dalla schermata principale (non più nascosta nel tab). Clic destro sui cursori tonali per la nuova **ruota tinta visuale** (hue wheel), utile per bilanciare le tonalità durante le regolazioni locali[^dt54].

### Esempi pratici

#### ✅ Correzione di un ritratto in controluce
- Problema: soggetto scuro, sfondo sovraesposto  
- Soluzione:  
  1. Attivare `display exposure mask` per verificare che la maschera distingua bene il volto (–2.5 EV) dal cielo (–0.5 EV)  
  2. Con il mouse sul volto: rotellina **su** per +0.7 EV  
  3. Con il mouse sul cielo: rotellina **giù** per –0.4 EV  
  4. Ridurre `opacity` a **85%** per evitare un effetto "incollato"  
  5. Usare `mask contrast compensation` a **+0.25** per accentuare la separazione volto/cielo[^nightsky]

#### ✅ Paesaggio con finestra soleggiata (HDR)
- Problema: interni bui, finestra bianca  
- Soluzione:  
  1. Nella scheda **Masking**, impostare `smoothing diameter` a **8%**, `edges refinement` a **500**, `filter diffusion` a **2**  
  2. Nella scheda **Advanced** usare la bacchetta magica su `mask exposure compensation` per centrare l’istogramma  
  3. Nella scheda **Advanced**, abbassare il punto a **–6.0 EV** (interni) di –1.2 EV e alzare il punto a **+0.0 EV** (finestra) di +0.3 EV  
  4. Se servono transizioni più fluide, spostare `curve smoothing` verso destra (sotto circa 0.6)[^dt48]

#### ✅ Selezione di fiori viola con maschera parametrica
*Da [ENG] darktable masks Episode 4 (video-tutorials)*[^4z70D5zRAXw]  
- Problema: isolare i fiori viola da uno sfondo verde omogeneo  
- Soluzione:  
  1. Nella scheda **Advanced**, espandere **«parametric mask»**, selezionare spazio colore **JzCzhz**, canale **hZ** (tonalità)  
  2. Impostare il triangolo inferiore sinistro su **hZ = 263** (viola) e quello superiore destro su **hZ = 275**, con ampiezza di 12 unità  
  3. Regolare `mask contrast` (il cursore di fusione, mostrato in %) per aumentare la distinzione tra viola e verde  
  4. Attivare `input after blur` per applicare la maschera dopo la sfocatura della maschera, migliorando la coerenza tonale  
  5. Applicare `boost factor` a **+0.6 EV** per schiarire solo i fiori viola, lasciando inalterato lo sfondo[^4z70D5zRAXw]

## Domande frequenti

### Problema: Maschera con artefatti "a grana" o "a blocchi"
Questo indica una `mask quantization` troppo alta o una `smoothing diameter` insufficiente. Riduci `mask quantization` a **0.0** e aumenta `smoothing diameter` a **6–8%**, quindi verifica con `display exposure mask`. Se persiste, passa da `eigf` a `averaged eigf` per mitigare la sfocatura eccessiva[^dt48].

### Problema: Effetto "halo" attorno ai bordi dopo regolazione
Di solito dipende da un valore troppo basso di `edges refinement/feathering` (valori bassi danno gradienti più morbidi ma possono produrre aloni) o da uno `smoothing diameter` troppo grande rispetto alla scala dei dettagli: alza il feathering e riduci il diametro per far seguire meglio i contorni alla maschera. Un `curve smoothing` oltre circa 0.6 non causa aloni ma oscillazioni della curva[^dt48].

### Problema: Nessun effetto visibile anche dopo regolazione della curva
Verifica che l’istogramma della maschera copra effettivamente il range EV del punto modificato: se il punto a –4.0 EV è attivo ma l’istogramma della maschera ha picco solo tra –1.0 e 0 EV, quel punto non influenzerà nulla. Usa la bacchetta magica su `mask exposure compensation` e `mask contrast compensation` per espanderlo[^dt54].

## Preset integrati

I preset integrati sono accessibili dal menu preset del modulo[^dt48]:

| Preset | Quando usarlo | Note |
|---|---|---|
| `compress shadows/highlights \| EIGF \| strong` / `medium` / `soft` | Immagini con ampio DR e necessità di compressione | Filtro `eigf` (default): sfocatura della maschera indipendente dall'esposizione |
| `compress shadows/highlights \| GF \| strong` / `medium` / `soft` | Stessi casi, con il filtro guidato classico | Filtro `guided filter` |
| `contrast tone curve \| soft` / `medium` / `strong` | Aggiungere contrasto tonale globale | Curva di contrasto applicata tramite gli slider EV |
| `relight: fill-in` | Schiarire le ombre come con un pannello di riempimento | Solleva le zone scure |
| `simple tone curve` | Punto di partenza per curve personalizzate | — |
| `mask blending \| all purposes`, `mask blending \| people with backlight` | Uso del modulo come generatore di maschere | Impostazioni della maschera ottimizzate per il blending |

## Riferimenti visuali

![Interfaccia del modulo tone equalizer (Equalizzatore toni) in darktable](../images/ui-tone-equalizer.png)
*Il modulo «tone equalizer» (Equalizzatore toni) nell'interfaccia di darktable (vista darkroom).*

## Risorse

> *Il Tone Equalizer -- Understanding the Masking Tab* è un articolo tecnico dettagliato disponibile su darktable.info e discusso ampiamente nel forum pixls.us[^pixls-te].  
> La community darktable.fr offre tutorial in francese sul Tone Equalizer con esempi before/after[^dtfr-te].  
> Il video *Full b&w edits in darktable for street photography* dimostra l’uso avanzato del modulo per il controllo locale del contrasto in immagini monocromatiche[^f9sz].

## Fonti

[^manual]: *darktable User Manual -- Tone Equalizer*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/tone-equalizer/)
[^dt48]: *darktable user manual - tone equalizer*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/tone-equalizer/)
[^dt54]: *[darktable 5.4 UPDATE](https://www.youtube.com/watch?v=yiTqUgoWg6Q)* -- A Dabble in Photography
[^lowlight]: *[Lowlight photos](https://www.youtube.com/watch?v=O7wXgmQZqiU)* -- A Dabble in Photography
[^nightsky]: *[Night Sky Full Edit](https://www.youtube.com/watch?v=5P0Yj_vqy5w)* -- A Dabble in Photography
[^pixls-te]: *discuss.pixls.us -- Tone Equalizer discussions*
[^dtfr-te]: *darktable.fr -- Tutorials Tone Equalizer*
[^f9sz]: *[Full b&w edits in darktable for street photography](https://www.youtube.com/watch?v=f9szYMJ9wYo)* -- A Dabble in Photography
[^4z70D5zRAXw]: *[ENG] darktable masks Episode 4*, [YouTube](https://www.youtube.com/watch?v=4z70D5zRAXw)
[^KABRMukapek]: *[ENG] Darktable first steps EP04*, [YouTube](https://www.youtube.com/watch?v=KABRMukapek)
