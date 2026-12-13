# Bilanciamento colore RGB (color balance rgb)

Il modulo **color balance rgb** porta nel flusso scene-referred di darktable gli strumenti di color grading del cinema. Può servire a scopo correttivo o creativo e agisce su croma, saturazione e luminanza a tonalità costante [^manual-cbrgb]. Non è adatto a chi non conosce la teoria del colore: il manuale consiglia ai principianti di limitarsi a `global chroma` e `global vibrance` finché non hanno familiarità con le dimensioni del colore [^manual-cbrgb].

I coloristi dividono il grading in due fasi: il *primary* (correggere le dominanti e creare un punto di partenza neutro) e il *secondary* (dare all'immagine il suo aspetto finale). Questo modulo si occupa soprattutto del secondary [^manual-cbrgb].

!!! info "Non sostituisce color calibration"
    Il primary color-grading, cioè la correzione dell'illuminante, spetta al modulo **color calibration**, che lavora in un quadro fisico più adatto a questo compito. Un primary neutro rende il secondary facile da trasferire tra immagini (stili, preset, copia e incolla) [^manual-cbrgb].

## Panoramica

Il modulo è un miglioramento dello standard ASC CDL (American Society of Cinematographers Color Decision List): usa maschere alfa per ripartire l'effetto tra ombre e luci, mentre il CDL classico agisce sull'intera gamma di luminanza [^manual-cbrgb].

Lavora in due spazi colore distinti [^manual-cbrgb]:

- **Spazio RGB lineare progettato per il color grading**: usato per i controlli *4 ways*, *chroma*, *vibrance* e *contrast*. Ha una spaziatura uniforme delle tonalità percettive e mantiene una luminanza in scala fisica.
- **Spazio JzAzBz o darktable UCS**, a seconda della `saturation formula`: usato per *saturation* e *brilliance*. Delle due formule, solo *darktable UCS (2022)* tiene conto dell'effetto Helmholtz-Kohlrausch (i colori molto saturi appaiono più luminosi dei grigi e dei pastello a pari luminanza).

Il modulo si aspetta un input scene-referred lineare e produce un output scene-referred non lineare. Il manuale indica come ingresso «linear, RGB, scene-referred» e come uscita «non-linear, RGB, scene-referred»; in particolare `contrast` e `power` delinearizzano il segnale [^manual-cbrgb][^src-cbrgb].

In uscita il modulo controlla che i colori rientrino nello spazio RGB di lavoro della pipeline (Rec. 2020 per impostazione predefinita) e applica un *soft saturation clipping* a tonalità costante: i colori fuori gamut sono riportati verso il colore in gamut più vicino scalando croma e luminosità. Questo permette di usare regolazioni più decise senza uscire dall'intervallo valido [^manual-cbrgb].

## Flusso di lavoro consigliato

Il flusso ideale prevede tre fasi:

<svg class="pipe" viewBox="0 0 900 106" role="img" aria-label="1. Correzione primaria (color calibration) → 2. Color grading (color balance rgb) → 3. Compressione tonale (tone mapper)"><defs><marker id="pa-colorbalancergb1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="144.0" y="47.4" text-anchor="middle">1. Correzione primaria</text><text class="pipe-m" x="144.0" y="67.4" text-anchor="middle">(color calibration)</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">2. Color grading</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">(color balance rgb)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Compressione tonale</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">(tone mapper)</text><path class="pipe-arr" d="M278.0 53.0H314.0" marker-end="url(#pa-colorbalancergb1)"/><path class="pipe-arr" d="M584.0 53.0H620.0" marker-end="url(#pa-colorbalancergb1)"/></svg>

!!! tip "Posizione nella pipeline"
    Il manuale assegna la correzione primaria a `color calibration` e indica `color balance rgb` come modulo per la saturazione «earlier in the pipeline» rispetto al tone mapper [^manual-cbrgb][^manual-guide]. Il modulo si aspetta dati scene-referred lineari. La posizione esatta nell'ordine predefinito della pipeline non è stata verificata in questa pagina: controllala nel modulo *module order* di darktable.

### Passo 1: Scegliere il punto di partenza

Il menu *Presets* del modulo contiene quattro preset, tutti della famiglia *basic colorfulness* (valori nella sezione *Tabella preset built-in*) [^src-cbrgb]. Il manuale cita il preset di *basic colorfulness* come punto in cui gestire la saturazione, prima del tone mapper [^manual-guide].

### Passo 2: Regolazione globale (scheda Master)

La scheda **Master** raccoglie `hue shift`, `global vibrance`, `contrast` e i controlli di chroma, saturation e brilliance (globali e per maschera tonale):

- **Hue shift**: ruota tutti i colori sul piano della cromaticità, a luminanza e croma costanti. Serve a rimuovere luce colorata riflessa su un soggetto o a cambiare rapidamente il colore di un oggetto; di solito conviene applicarlo localmente, con le maschere [^manual-cbrgb].
    - Intervallo: −180° / +180°. Predefinito: 0° [^src-cbrgb]
- **Global vibrance**: agisce sulla croma dando priorità ai colori a bassa croma, così quelli neutri guadagnano colore senza esagerare i pixel già colorati [^manual-cbrgb].
    - Intervallo: −100% / +100% (il cursore arriva a ±50%, oltre si digita il valore). Predefinito: 0% [^src-cbrgb]
- **Contrast**: agisce sulla luminanza a tonalità e croma costanti, attorno al `contrast gray fulcrum` (scheda *Masks*): al fulcro la luminanza resta invariata; con valori positivi sotto il fulcro si scurisce e sopra si schiarisce (negativi: il contrario) [^manual-cbrgb].
    - Intervallo: −100% / +100% (cursore ±50%). Predefinito: 0% [^src-cbrgb]

!!! warning "Contrast aumenta la gamma dinamica"
    L'algoritmo imita la parte centrale della curva di contrasto della pellicola, ma aumenta la gamma dinamica dell'immagine, e questo può invalidare le impostazioni del tone mapper (filmic rgb) a valle. Per il contrasto globale il manuale consiglia `tone equalizer`; lo slider `contrast` è più adatto a correzioni con maschera (ad esempio primo piano o sfondo) [^manual-cbrgb].

### Passo 3: Affinamento tonale (scheda 4 ways)

La scheda **4 ways** contiene quattro gruppi di controlli (*global offset*, *shadows lift*, *highlights gain*, *global power*). Ciascuno ha tre cursori, `luminance`, `hue` e `chroma`, che definiscono un colore in coordinate indipendenti e producono uno spostamento di colore su tutta l'immagine o su un intervallo di luminanza [^manual-cbrgb].

| Sezione | Equivalente CDL | Funzione | Cursore luminance (limite hard / cursore) | Cursore chroma (limite hard / cursore) |
|---------|-----------------|----------|------------------------------------------|----------------------------------------|
| **Global offset** | Offset | Somma un valore RGB costante a tutti i pixel (come il black offset di exposure); non usa maschere | −100% / +100% (cursore ±5%) | 0% / 100% (cursore 0% / 1%) |
| **Shadows lift** | Lift (implementato in modo diverso) | Moltiplica per un valore RGB costante i pixel selezionati dalla maschera ombre | −100% / +100% (cursore ±100%) | 0% / 100% (cursore 0% / 50%) |
| **Highlights gain** | Slope | Moltiplica per un valore RGB costante i pixel selezionati dalla maschera luci | −100% / +100% (cursore ±50%) | 0% / 100% (cursore 0% / 20%) |
| **Global power** | Power | Applica un esponente RGB costante; non è mascherato e richiede la normalizzazione con `white fulcrum` | −100% / +100% (cursore ±25%) | 0% / 100% (cursore 0% / 10%) |

In tutte le sezioni `hue` va da 0° a 360° e i valori predefiniti di luminance, hue e chroma sono 0 [^manual-cbrgb][^src-cbrgb]. Il cursore (soft limit) è l'intervallo comodo da usare con il mouse; il limite hard si raggiunge digitando il valore.

!!! tip "Offset, lift e gain"
    `global offset` somma un valore costante a tutti i pixel senza maschere, mentre `lift` e `gain` moltiplicano i pixel selezionati rispettivamente dalle maschere ombre e luci. Ogni cursore `hue` ha un selettore che calcola il colore opposto di una zona dell'immagine, utile per annullare una dominante; con Ctrl+clic sul selettore si preleva invece il colore stesso [^manual-cbrgb].

## Parametri principali

| Parametro | Intervallo (limite hard) | Predefinito | Descrizione |
|-----------|--------------------------|-------------|-------------|
| **Hue shift** | −180° / +180° | 0° | Rotazione dei colori sul piano della cromaticità a luminanza e croma costanti; di solito meglio applicata localmente con le maschere [^manual-cbrgb][^src-cbrgb]. |
| **Global vibrance** | −100% / +100% | 0% | Aumenta la croma dei colori a bassa croma, senza sovraccaricare quelli già colorati. |
| **Contrast** | −100% / +100% | 0% | Contrasto sulla luminanza attorno al `contrast gray fulcrum`. |
| **Global chroma** | −100% / +100% | 0% | Modifica la croma in proporzione al valore, a tonalità e luminanza costanti, in uno spazio lineare. |
| **Global saturation** | −100% / +100% | 0% | Modifica croma e luminanza in uno spazio percettivo, a tonalità costante. |
| **Global brilliance** | −100% / +100% | 0% | Modifica luminanza e croma in uno spazio percettivo, in direzione ortogonale alla saturazione: l'effetto è vicino a un cambio di esposizione scalato percettivamente. Il manuale sconsiglia valori fuori da ±20%, che rischiano di creare artefatti. |

Per `global chroma`, `global saturation` e `global brilliance` (come per vibrance e contrast) esistono anche i controlli per ombre, mezzi toni e luci, che usano le maschere di luminanza [^manual-cbrgb]. Il cursore di `global vibrance`, `contrast` e `global chroma` copre ±50%; gli altri arrivano al limite hard [^src-cbrgb].

### Chroma o saturation?

Chroma e saturation si muovono in direzioni diverse sul piano (luminosità, croma). La croma di questo modulo usa uno spazio lineare scene-referred, la saturazione uno spazio percettivo. Usa `chroma` per mantenere la luminanza invariata; i suoi effetti possono però pesare di più su alcune tonalità, perché lo spazio non è completamente percettivo. La saturazione somiglia al mescolare vernice bianca a un colore di base: ridurre quella del rosso lo porta al rosa, mentre ridurre la sua croma lo porta a un grigio di pari luminanza. Per ottenere colori pastello usa la saturazione; per colori «laser», quasi monocromatici e con il rischio di un aspetto sintetico, la croma [^manual-cbrgb].

## Parametri avanzati (scheda Masks)

La scheda **Masks** contiene i controlli ausiliari delle altre schede. Le tre maschere di luminanza si calcolano all'ingresso del modulo, quindi non risentono delle modifiche di luminanza fatte al suo interno. Solo le maschere ombre e luci si controllano direttamente: quella dei mezzi toni è calcolata indirettamente dalle altre [^manual-cbrgb].

| Parametro | Funzione | Intervallo (limite hard) | Predefinito |
|-----------|----------|--------------------------|-------------|
| **Saturation formula** | Algoritmo di saturazione: `JzAzBz (2021)` o `darktable UCS (2022)` | due opzioni | `darktable UCS (2022)` |
| **Shadows fall-off** | Morbidezza della transizione da opaco a trasparente della maschera ombre | 0% / 300% | 100% |
| **Mask middle-gray fulcrum** | Luminanza in cui tutte e tre le maschere hanno il 50% di opacità; definisce come l'immagine si separa in ombre e luci | 0% / 100% | 18,45% |
| **Highlights fall-off** | Morbidezza della transizione della maschera luci | 0% / 300% | 100% |
| **White fulcrum** | Luminanza del punto di bianco, in EV; normalizza `global power` e i livelli di luminosità | −16 EV / +16 EV (cursore ±2 EV) | 0 EV |
| **Contrast gray fulcrum** | Luminanza lasciata invariata dal `contrast` | 0% / 100% (cursore 10% / 50%) | 18,45% |

I valori provengono dal sorgente [^src-cbrgb]; le funzioni dal manuale [^manual-cbrgb]. Accanto a ciascun cursore di fall-off e al fulcro delle maschere c'è un pulsante che mostra la maschera corrispondente (ombre, mezzi toni, luci) come scacchiera: l'area ancora visibile è quella influenzata dai cursori di ombre, mezzi toni e luci nelle altre schede. L'anteprima mostra l'uscita del modulo, quindi puoi attivarla durante le regolazioni.

I selettori accanto a `white fulcrum` e a `contrast gray fulcrum` impostano il valore dall'area selezionata: il primo sulla luminanza massima, il secondo sulla luminanza media. Quest'ultimo assume che la luminanza media sia vicina al grigio medio, il che non vale con alte luci speculari, sorgenti luminose primarie nell'inquadratura o immagini low-key e high-key. Se hai impostato la luminosità globale con `exposure`, il valore corretto del fulcro dovrebbe stare intorno al 18-20% [^manual-cbrgb].

!!! info "Perché darktable UCS"
    La formula `darktable UCS (2022)` tiene conto dell'effetto Helmholtz-Kohlrausch, ha una mappatura del gamut integrata più accurata ed efficiente di quella ottenibile con JzAzBz e rende i cambi di saturazione più omogenei lungo la scala di luminosità. `JzAzBz (2021)` è l'algoritmo originale e ha un comportamento non uniforme vicino al nero, dove scurisce troppo i colori [^manual-cbrgb].

!!! warning "Imposta white fulcrum"
    Il manuale raccomanda di impostare almeno `white fulcrum`: lasciarlo al valore predefinito può introdurre artefatti nei moduli successivi (l'esempio citato è la ricostruzione delle alte luci di filmic rgb) [^manual-cbrgb].

## Consigli pratici

- **Vibrance, chroma e saturation**: `global vibrance` dà priorità ai colori a bassa croma; `global chroma` e `global saturation` agiscono in modo uniforme ma in spazi diversi (vedi sopra).
- **Color grading a più tinte**: per dare una tinta diversa a ombre e luci usa i cursori `hue` e `chroma` di `shadows lift` e `highlights gain` (scheda 4 ways). Il selettore dei cursori `hue` trova l'opposto cromatico di una dominante: utile per neutralizzarla.
- **Global power**: richiede di regolare `white fulcrum`. Il manuale ricorda che `highlights gain` corrisponde allo *slope* del CDL e `global power` al suo *power* [^manual-cbrgb].
- **Contrasto di luminanza**: oltre a `contrast`, il manuale indica di desaturare le luci e risaturare le ombre, oppure di aggiungere brilliance nelle luci e toglierla nelle ombre, oppure di usare luminance negativa in `shadows lift` e positiva in `highlights gain`. I metodi differiscono per come l'effetto è pesato rispetto all'input. La maggior parte del contrasto di luminanza conviene farla in filmic rgb e tone equalizer, lasciando a questo modulo gli ultimi ritocchi [^manual-cbrgb].

!!! tip "Bianco e nero"
    Con `global chroma` a −100% non si ottiene un vero monocromatico, ma un bianco e nero leggermente tinto: lo spazio RGB usato ha un punto bianco D65 definito in uno spazio diverso da quello di darktable (CIE XYZ 1931) e non esiste una conversione esatta. Per un bianco e nero vero basato sulla luminanza il manuale indica il preset *B&W: luminance-based* di `color calibration` [^manual-cbrgb].

### Esempio: dominante diversa tra ombre e luci

Una scena con zone illuminate dal sole e zone in ombra, o con più luci artificiali, ha spesso dominanti diverse in ombre e luci, e un solo bilanciamento del bianco non le corregge tutte. Procedimento:

1. Dopo aver corretto l'illuminante con `color calibration`, apri `color balance rgb` e vai nella scheda **4 ways**.
2. Con il selettore accanto a `hue` di `shadows lift` campiona una zona in ombra che dovrebbe essere neutra: il selettore calcola il colore opposto alla dominante [^manual-cbrgb].
3. Regola `chroma` finché la dominante è neutralizzata.
4. Ripeti per le luci con `highlights gain`.
5. Nella scheda **Masks** usa i pulsanti di anteprima e, se serve, `mask middle-gray fulcrum`, `shadows fall-off` e `highlights fall-off` per controllare dove finisce l'effetto sulle ombre e dove sulle luci [^manual-cbrgb].

### Esempio: stile a due tinte (ad esempio freddo e caldo)

1. Parti dall'impostazione predefinita o da uno dei preset *basic colorfulness* (non esistono preset nativi per look a due tinte: lo ottieni con i controlli del modulo e lo salvi come preset tuo) [^src-cbrgb].
2. Nella scheda **4 ways** dai a `highlights gain` una `hue` e una `chroma` contenute.
3. Dai a `shadows lift` una `hue` diversa (ad esempio quasi opposta) e una `chroma` contenuta.
4. Regola `shadows fall-off`, `highlights fall-off` e `mask middle-gray fulcrum` per ottenere la transizione che preferisci, controllando le maschere con i pulsanti di anteprima.

I valori numerici dipendono dall'immagine: parti da poco e verifica a occhio.

## Tabella preset built-in

darktable include quattro preset, tutti della famiglia *basic colorfulness*. Lasciano a zero i controlli di 4 ways, hue shift, vibrance, contrast, brilliance e `global chroma` (tranne *legacy*) e usano le impostazioni di fall-off, `mask middle-gray fulcrum` e `contrast gray fulcrum` predefinite [^src-cbrgb]. Differiscono per i valori di chroma e saturation:

| Preset | Formula | Global chroma | Global saturation | Saturation ombre | Saturation mezzi toni | Saturation luci |
|---|---|---|---|---|---|---|
| **basic colorfulness \| standard** | darktable UCS | 0% | 20% | 25% | 0% | −25% |
| **basic colorfulness \| natural skin** | darktable UCS | 0% | 20% | 30% | 0% | −50% |
| **basic colorfulness \| vibrant colors** | darktable UCS | 0% | 20% | 50% | 0% | −25% |
| **basic colorfulness \| legacy** | JzAzBz | 20% | 0% | 10% | 5% | −5% |

Il preset *legacy* usa JzAzBz, la formula originale, e la croma globale anziché la saturazione globale. Per altri look (teal & orange, bianco e nero, ecc.) non esistono preset nativi. Per i singoli preset non sono state verificate indicazioni d'uso ufficiali: i valori sopra sono quelli del sorgente.

!!! example "Confronta i preset: trascina il cursore"
    --8<-- "snippets/compare-colorbalancergb.md"

## Domande frequenti

### Problema: dopo aver usato `global power` compaiono artefatti nelle alte luci

`global power` è una funzione che si comporta in modo diverso sopra e sotto 1 e, in una pipeline senza limiti dove il bianco è tipicamente maggiore di 1, va normalizzata con `white fulcrum`. Se lo lasci al valore predefinito (0 EV) possono comparire artefatti nei moduli a valle, ad esempio nella ricostruzione delle alte luci di filmic rgb. Usa il selettore accanto a `white fulcrum` per impostarlo sulla luminanza massima di una zona selezionata [^manual-cbrgb].

### Problema: `global chroma` a −100% non dà un bianco e nero puro

Vedi il riquadro *Bianco e nero*: il risultato resta leggermente tinto per una discrepanza tra i punti bianco degli spazi colore usati. Per un bianco e nero vero usa il preset di `color calibration` basato sulla luminanza [^manual-cbrgb].

### Problema: la saturazione scurisce troppo i colori vicino al nero

Succede con la formula `JzAzBz (2021)`, che ha un comportamento non uniforme vicino al nero. Passa a `darktable UCS (2022)` nella scheda **Masks**: è la formula predefinita del modulo e di tutti i preset *basic colorfulness* tranne *legacy* [^manual-cbrgb][^src-cbrgb].

## Riferimenti visuali

![Interfaccia del modulo color balance rgb (Bilanciamento colore RGB) in darktable](../images/ui-color-balance-rgb.png)
*Il modulo «color balance rgb» (Bilanciamento colore RGB) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- Manuale ufficiale darktable, color balance rgb: [https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-balance-rgb/](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-balance-rgb/) [^manual-cbrgb]
- Video tutorial «Colour balance rgb» (A Dabble in Photography, in inglese): [https://www.youtube.com/watch?v=SmeUXCtNNh0](https://www.youtube.com/watch?v=SmeUXCtNNh0) [^color-balance-rgb-video]

## Fonti

[^manual-cbrgb]: darktable user manual {{ dt_version }}, color balance rgb: <https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-balance-rgb/>
[^manual-guide]: darktable user manual {{ dt_version }}, sezione sulla saturazione e sul tone mapping, che rimanda al preset «add basic colorfulness» di color balance rgb: <https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/>
[^src-cbrgb]: darktable {{ dt_source_tag }}, `src/iop/colorbalancergb.c` (parametri `$MIN/$MAX/$DEFAULT`, `gui_init`, `init_presets`), tag `release-{{ dt_source_tag }}`.
[^color-balance-rgb-video]: [ENG] Colour balance rgb, video-tutorials, A Dabble in Photography, 2026-04-12
