# AgX

Il modulo **AGX** e' un tone mapper ispirato all'AgX di Blender: deriva dalla display transform omonima di T. J. Sobotka, Eary_Chow, Sakari Kapanen e altri. Il suo punto di forza e' una gestione del colore avanzata (le *primarie*) che garantisce un aspetto naturale, simile alla pellicola, evitando la sovrasaturazione tipica dei tone mapper piu' semplici. Si affianca a Filmic RGB e Sigmoid per la compressione tonale scene-referred.[^agx-guide][^manual-agx]

!!! info "Applicare AGX automaticamente"
    Puoi attivare AGX in automatico sulle nuove immagini impostando `preferences > processing > auto-apply pixel workflow defaults` su `scene-referred (AgX)`.[^manual-agx]

## Panoramica

AGX gestisce due aspetti fondamentali in un unico modulo:

1. **Compressione tonale** (scheda *settings*) -- comprime l'ampia gamma dinamica del RAW nel range visualizzabile dello schermo
2. **Gestione del colore** (scheda *primaries*) -- controlla attenuazione e rotazione delle primarie prima della curva, e purity boost e reverse rotation dopo la compressione[^manual-agx]

AGX gestisce la saturazione con un approccio filmico: i colori molto luminosi si desaturano naturalmente.[^manual-agx] Le primarie servono a prevenire il cosiddetto effetto "**Notorious 6**": con una semplice curva per canale, gli oggetti colorati tendono a spostarsi verso colori primari o secondari puri e innaturali al crescere dell'intensita'.[^manual-agx]

## Flusso di lavoro consigliato

Il flusso di lavoro tipico con AGX si articola in tre fasi:[^agx-guide][^pipeline-beginner]

<svg class="pipe" viewBox="0 0 900 106" role="img" aria-label="1. Esposizione → 2. AGX (compressione tonale) → 3. Bilanciamento colore RGB"><defs><marker id="pa-agx1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="144.0" y="57.4" text-anchor="middle">1. Esposizione</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">2. AGX</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">(compressione tonale)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Bilanciamento</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">colore RGB</text><path class="pipe-arr" d="M278.0 53.0H314.0" marker-end="url(#pa-agx1)"/><path class="pipe-arr" d="M584.0 53.0H620.0" marker-end="url(#pa-agx1)"/></svg>

!!! tip "Regola d'oro: esponi prima, comprimi dopo"
    Imposta **sempre** l'esposizione globale *prima* di toccare AGX. Il tone mapper lavora sui dati gia' esposti; se l'esposizione e' sbagliata, nessun parametro di AGX potra' recuperare la situazione.[^agx-guide]

### Passo 1: Auto Tune Levels

Il primo passo pratico in AGX e' quasi sempre il pulsante **Auto Tune Levels**:[^agx-guide]

- Cliccalo una sola volta all'inizio dell'editing
- Calcola automaticamente i punti di bianco e nero dell'immagine
- Funziona meglio se l'esposizione globale e' gia' stata regolata[^pipeline-beginner]

### Passo 2: Contrasto

Il parametro **Contrast** imposta la pendenza della curva nel punto pivot (valore scalato internamente per mantenere coerente il contrasto di output):[^manual-agx]

- **Default**: 3.00 in darktable 5.6 (i tutorial su darktable 5.4 partono da 2.80)
- **Aumenta** per piu' impatto visivo (tipicamente 3.0-4.5)
- **Riduci** per scene gia' contrastate o per un look piu' morbido[^agx-guide]

!!! example "Prova tu: trascina il cursore"
    --8<-- "snippets/sweep-agx-contrast.md"

!!! tip "Valuta il contrasto a distanza"
    Riduci la dimensione di visualizzazione dell'immagine (Ctrl + -) per percepire meglio l'impatto globale del contrasto, invece di lavorare sempre zoomato al 100%.[^pipeline-beginner]

### Passo 3: Shoulder e Toe Power

Questi due parametri controllano separatamente le estremita' della curva:[^agx-guide]

| Parametro | Cosa controlla | Effetto pratico |
|-----------|---------------|-----------------|
| **Shoulder Power** | Compressione alte luci | Determina quanto in fretta il contrasto cala avvicinandosi al bianco: valori alti = curva piu' decisa, che mantiene il contrasto piu' a lungo prima di un roll-off piu' brusco.[^manual-agx] |
| **Toe Power** | Compressione ombre | Determina quanto in fretta il contrasto cala avvicinandosi al nero: valori alti = curva piu' decisa, che mantiene il contrasto piu' a lungo prima di un roll-off piu' brusco.[^manual-agx] |

!!! warning "Non esagerare"
    Se il contrasto complessivo non basta a raggiungere il punto nero e/o bianco, una o entrambe le estremita' della curva possono "invertirsi" e shoulder/toe power diventano inefficaci. In tal caso compare un'icona di avviso accanto allo slider (con un suggerimento nel tooltip) e, con *show curve* espanso, la parte interessata della curva e' evidenziata in giallo.[^manual-agx]

## Parametri principali

| Parametro | Range tipico | Default | Descrizione |
|-----------|-------------|---------|-------------|
| **White relative exposure** | 2.0 - 8.0 EV | 6.50 EV | Punto piu' luminoso dell'immagine. Usa la pipetta per campionare.[^agx-guide] |
| **Black relative exposure** | -4.0 - -15.0 EV | -10.00 EV | Punto piu' scuro dell'immagine. Usa la pipetta per campionare.[^agx-guide] |
| **Dynamic range scaling** | -50% - +200% | +10.00% | Margine di sicurezza applicato quando si usano i picker per selezionare white e black relative exposure.[^manual-agx] |
| **Pivot relative exposure** | Variabile | +0.00 EV | Punto di massimo contrasto sulla curva. Spostalo sulla zona dell'immagine che vuoi sia piu' nitida.[^agx-guide] |
| **Pivot target output** | 0% - 50% | 18.00% | Luminanza di output del pivot. 18% corrisponde al grigio medio (riflettanza neutra).[^agx-guide] |
| **Contrast** | 0.1 - 5.0 | 3.00 | Pendenza della curva S. Controlla il contrasto globale.[^agx-guide] |
| **Shoulder power** | 1.0 - 5.0 | 3.30 | Controllo della compressione nelle alte luci.[^agx-guide] |
| **Toe power** | 1.0 - 5.0 | 1.50 | Controllo della compressione nelle ombre.[^agx-guide] |

## Parametri avanzati della curva

Espandendo la sezione *Advanced Curve Parameters*, si trovano controlli aggiuntivi:[^agx-guide]

| Parametro | Funzione | Quando usarlo |
|-----------|----------|---------------|
| **Shoulder start** | Dove inizia la compressione delle luci | Per anticipare o ritardare la curva nella zona luminosa[^agx-guide] |
| **Toe start** | Dove inizia la compressione delle ombre | Per controllare da dove parte la curva nelle zone scure[^agx-guide] |
| **Target white** | Limite superiore a cui converge la curva, relativo al picco di output | Default 100%. Abbassalo per limitare la luminanza massima di output.[^manual-agx] |
| **Target black** | Luminanza minima di output | Alza leggermente (1-3%) per effetto "pellicola sbiadita" (black lift)[^agx-guide] |
| **Curve Y gamma** | Sposta la rappresentazione del pivot sull'asse y senza cambiarne la luminanza di output (default 2.2; parametro interno, non deve coincidere col gamma del display) | Serve a mantenere la forma a S della curva, cosi' che shoulder/toe power restino efficaci. Disabilitato se e' attiva *keep the pivot on the diagonal*.[^manual-agx] |
| **Slope** (sezione *look*) | Moltiplica i valori di output; il nero non e' influenzato | Valori sopra 1 schiariscono e aumentano il contrasto, sotto 1 scuriscono e riducono il contrasto. Operazione display-referred: puo' causare clipping[^manual-agx] |

!!! warning "Parametri da non toccare (di solito)"
    I seguenti parametri sono sconsigliati per l'uso quotidiano:[^agx-guide]

    - **Dynamic range scaling** -- e' solo un margine di sicurezza per i picker (default +10%)
    - **Target white/black** estremi -- effetto sbiadito innaturale
    - **Parametri avanzati della curva** -- usa solo se shoulder/toe non sono sufficienti

## Gestione del colore in AGX

La seconda faccia di AGX e' la gestione cromatica[^agx-guide][^dt54-update], accessibile dalla scheda *primaries* del modulo stesso (non da *color calibration*, che non ha questi parametri).

### Attenuazione delle primarie (Before Tone Mapping)

Prima della compressione tonale, puoi desaturare selettivamente i canali RGB:[^dt54-update]

| Parametro | Funzione | Valore tipico |
|-----------|----------|---------------|
| **Red attenuation** | Desatura i rossi prima del tone mapping | 10-30%[^dt54-update] |
| **Green attenuation** | Desatura i verdi prima del tone mapping | 0-10%[^dt54-update] |
| **Blue attenuation** | Desatura i blu prima del tone mapping | 10-70% (scene con blu saturi)[^dt54-update] |
| **Red/Green/Blue rotation** | Ruota la tonalità del canale | +/- 1-5°[^dt54-update] |

!!! tip "Perche' attenuare prima del tone mapping"
    I colori troppo saturi e luminosi vengono troncati a valori massimi sullo schermo (clipping cromatico). Attenuandoli *prima* della compressione, li porti in uno "spazio sicuro" dove il tone mapper puo' gestirli correttamente.[^dt54-update]

### Recupero della purezza (After Tone Mapping)

Dopo la compressione, puoi recuperare la vividezza cromatica persa:[^dt54-update]

| Parametro | Funzione | Quando usarlo |
|-----------|----------|---------------|
| **Reverse all** / **Set from above** | *Reverse all* imposta il processing come se i master reversal fossero al 100% e i purity boost uguali alle attenuazioni; *Set from above* copia i valori dalla sezione *before tone mapping* e lascia gli slider regolabili | Per semplificare l'interfaccia o come punto di partenza[^manual-agx] |
| **Master purity boost** | Moltiplicatore globale dei purity boost per canale | Per aumentare o ridurre in blocco il loro effetto[^manual-agx] |
| **Red/Green/Blue purity boost** | Ripristina la purezza cromatica dopo la curva | Piu' colore, ma con artefatti se esagerato; combinato con l'attenuazione desatura selettivamente le luci[^manual-agx] |

### Reversals (inversioni)

I controlli *reversal* permettono di "tornare indietro" parzialmente sulle correzioni applicate:[^dt54-update]

| Parametro | Funzione |
|-----------|----------|
| **Master rotation reversal** | Moltiplicatore globale delle reverse rotation per canale |
| **Red/Green/Blue reverse rotation** | Inverte, in parte o del tutto, gli spostamenti di tonalita' introdotti dalle rotazioni delle primarie (soprattutto in ombre e mezzitoni) |

!!! info "Come funzionano le reversals"
    Le reverse rotation possono invertire solo in parte gli spostamenti di tonalita' (quelle sulle luci dovuti al "Notorious 6" non vengono recuperati del tutto); per la saturazione si usano invece i purity boost.[^manual-agx]

## Uso della pipetta (eyedropper)

AGX offre strumenti pipetta per impostare automaticamente i parametri:[^agx-guide]

| Strumento | Cosa fa | Come usarlo |
|-----------|---------|-------------|
| **Auto tune levels** | Calcola white/black exposure | Clicca una volta dopo aver regolato l'esposizione[^agx-guide] |
| **Picker del pivot** | Quello accanto a *pivot relative exposure* regola solo l'input del pivot; quello accanto a *pivot target output* regola input e output, cercando di mantenere la luminosita' media della zona | Usalo su una zona uniforme del soggetto[^manual-agx] |

!!! tip "Tecnica del rettangolo"
    Per risultati piu' prevedibili usa i picker su aree uniformi: transizioni tonali improvvise nell'area selezionata fanno variare molto i valori medi, quindi pivot input e output.[^manual-agx]

## Casi d'uso pratici

### Ritratti

Per i ritratti, AGX offre toni della pelle naturali e buona gestione delle alte luci:[^agx-guide]

1. **Esposizione**: regola per esporre correttamente il volto (spesso +0.5 a +1.5 EV)
2. **Auto tune levels** per impostare i punti bianco/nero
3. **Contrast**: 2.80-3.50 (moderato, non aggressivo)
4. **Shoulder power**: 1.55-2.00 (protegge le alte luci della pelle)
5. **Toe power**: 1.55-2.00 (apre le ombre senza appiattire)
6. **Color balance RGB**: preset *Basic Colorfulness - Standard* per saturazione naturale[^agx-guide]

!!! tip "Toni della pelle"
    Se i toni della pelle risultano troppo saturi, usa il *Color Equalizer* sulla saturazione per desaturare selettivamente la zona dei rossi/arancioni.[^dragan-effect]

### Paesaggi

I paesaggi beneficiano della gestione avanzata della dinamica di AGX:[^landscape]

1. **Exposure**: esponi per le alte luci (proteggi il cielo)
2. **Auto tune levels**
3. **Contrast**: 3.0-4.5 (i paesaggi reggono contrasti piu' alti)
4. **Shoulder power**: 2.0-3.0 (recupera dettagli nel cielo)
5. **Toe power**: 1.55-2.50 (mantieni profondita' nelle ombre)
6. **Pivot**: campiona sulla zona principale (es. albero, montagna)[^landscape]

!!! tip "Maschere parametriche"
    Per paesaggi complessi, usa maschere parametriche su moduli Exposure aggiuntivi per lavorare separatamente su cielo, terreno e soggetti.[^landscape]

### Tramonti

I tramonti sono la sfida piu' difficile per un tone mapper a causa dei colori estremamente saturi:[^agx-guide]

1. **Exposure**: esponi per il cielo (spesso sottoesponi leggermente)
2. **Auto tune levels**
3. **Blue attenuation**: aumenta significativamente (30-70%) per evitare clipping dei blu[^dt54-update]
4. **Red attenuation**: 10-20% per gestire i rossi saturi[^dt54-update]
5. **Contrast**: 2.5-3.5
6. **Purity boost** (rosso/verde/blu o master): alza per recuperare vividezza dopo la compressione[^manual-agx]

!!! warning "Attenzione al color banding"
    I tramonti con colori molto saturi possono mostrare *color banding* (bande di colore) nelle zone di transizione. Se succede, aumenta l'attenuazione del blu e del rosso, poi recupera con i *purity boost*.[^dt52-release]

### Scene in scarsa luce (Lowlight)

Per foto scattate in condizioni di scarsa luce:[^lowlight]

1. **Exposure**: aumenta significativamente (+1.0 a +2.0 EV o piu')
2. **AgX** come tone mapper[^lowlight]; il profilo colore di uscita resta sRGB
3. **Black relative exposure**: spingi piu' in basso (-15 a -20 EV) per pulire il rumore nelle ombre[^lowlight]
4. **Shoulder power**: 2.0-2.5 (proteggi le luci artificiali)
5. **Toe power**: 1.5-2.0 (controlla le ombre sollevate dall'esposizione)
6. **Color Balance RGB**: usa la scheda *4 Ways* per color grading creativo nelle ombre e luci[^lowlight]

!!! tip "Foto ISO alti"
    Per foto ad alto ISO, AgX gestisce bene le dominanti cromatiche[^lowlight]; non esiste una variante "AGX+" né va scelto come profilo di output: si regolano invece le primarie nella scheda *primaries*.

### Effetto Dragan (ritratti drammatici)

Per il look ad alto contrasto stile Andrzej Dragan:[^dragan-effect]

1. Elaborazione base con AGX (contrasto medio-alto)
2. Duplica l'immagine
3. Sulla duplicata: converti in bianco e nero (Color Calibration - Monochrome)
4. Applica sfocatura (Blur module, gaussiano, raggio 15-20px)
5. Composite: trascina la duplicata nel riquadro del modulo
6. Regola l'opacita' del composite per controllare l'intensita'[^dragan-effect]

!!! info "Il modulo Composite e' fondamentale"
    Il modulo *Composite* sovrappone un'altra immagine gia' elaborata (qui la duplicata), con controlli di opacita', rotazione, scala, allineamento e spostamento. Dell'immagine sovrapposta viene calcolata solo la parte di pixelpipe fino a composite, e viene importata a 8 bit: vedi [composite](composite.md).

## I "Notorious 6"

Il manuale usa l'espressione "Notorious 6" per un effetto tipico delle curve per canale: i colori vivaci tendono a spostarsi verso i colori primari (rosso, verde, blu) e secondari (giallo, ciano, magenta) puri, in modo innaturale, man mano che l'intensita' cambia, soprattutto nelle alte luci.[^manual-agx]

AgX affronta il problema costruendo uno spazio colore su misura per la curva tonale: regolando le primarie *prima* della curva si ottiene un "percorso verso il bianco" piu' graduale, in cui i colori si desaturano e cambiano tonalita' in modo piu' naturale. Le curve per canale desaturano comunque le alte luci, indipendentemente dall'attenuazione; AgX sfrutta anzi lo spostamento "Notorious 6" per esaltare le variazioni di tonalita' date dalla rotazione delle primarie (ad esempio per ottenere tramonti arancioni invece che rosa). Quanto di questo spostamento consentire si controlla con lo slider *preserve hue* nella sezione *look*.[^manual-agx]

## AGX vs Filmic RGB vs Sigmoid

| Caratteristica | AGX | Sigmoid | Filmic RGB |
|---------------|-----|---------|------------|
| **Controlli colore** | Tab *primaries* dedicata (attenuazione, rotazione, purity boost, reverse rotation) | Sezione *primaries* comprimibile, piu' semplice | Non documentati qui |
| **Reversal della rotazione** | A scelta dell'utente | Sempre completo | -- |
| **Curva visualizzabile** | Si' (sezione *show curve*, non interattiva) | Non documentato qui | Si' |

!!! tip "Quale scegliere?"
    - **AGX**: default consigliato per la maggior parte delle situazioni. Eccelle con tramonti, paesaggi e scene ad alto contrasto cromatico.[^agx-guide]
    - **Sigmoid**: ancora ottimo per ritratti rapidi con toni della pelle naturali "out of the box".[^manual-sigmoid]
    - **Filmic RGB**: preferito da alcuni per il bianco e nero, dove offre un controllo granulare su curve e latitudine.[^dt52-release]

!!! danger "Usa un solo tone mapper alla volta"
    AGX e' un tone mapper: di norma si abilita un solo tone mapper per immagine (AGX, Sigmoid o Filmic RGB).[^manual-agx][^manual-sigmoid]

## Errori comuni e come evitarli

### 1. Non regolare l'esposizione prima di AGX

**Problema**: AGX applicato a un'immagine sotto/sovraesposta produce risultati scadenti.[^agx-guide]

**Soluzione**: Sempre il modulo *Exposure* prima, poi *Auto Tune Levels* in AGX.[^pipeline-beginner]

### 2. Contrast troppo alto

**Problema**: Se il contrasto complessivo non e' adeguato al range impostato, le estremita' della curva possono "invertirsi" e shoulder/toe power smettono di avere effetto (icona di avviso accanto agli slider, curva evidenziata in giallo).[^manual-agx]

**Soluzione**: Regola contrasto e *curve y gamma* (o attiva *keep the pivot on the diagonal*) finche' l'avviso scompare. Lo slider del contrasto va da 0.1 a 5.0 (range soft); per la maggior parte delle immagini restare tra 2.5 e 4.0 e' una buona regola pratica.[^manual-agx]

### 3. Ignorare l'attenuazione delle primarie

**Problema**: Colori molto saturi (tramonti, luci al neon) causano clipping cromatico e color banding.[^dt54-update]

**Soluzione**: Attenua i blu (e talvolta i rossi) *prima* del tone mapping, poi recupera con i *purity boost*.[^dt54-update]

### 4. Pivot mal posizionato

**Problema**: Il pivot di default (0 EV, 18% output) potrebbe non corrispondere al soggetto principale.[^agx-guide]

**Soluzione**: Usa la pipetta per campionare la zona dell'immagine che deve avere il massimo contrasto.[^agx-guide]

### 5. Dynamic range scaling aggressivo

**Problema**: Il dynamic range scaling e' un margine di sicurezza applicato quando si usano i picker per white e black relative exposure; un valore poco adatto sposta quei punti e puo' far perdere dettaglio.[^manual-agx]

**Soluzione**: Il default +10% va bene per la maggior parte dei casi; dopo i picker puoi comunque correggere a mano white e black relative exposure.[^manual-agx]

### 6. Target black troppo alto

**Problema**: Alzare troppo il target black (es. > 5%) crea un effetto "sbiadito" innaturale.[^agx-guide]

**Soluzione**: Se vuoi l'effetto pellicola, alza il target black gradualmente (1-3%) e valuta il risultato.[^agx-guide]

### 7. Curve avanzata senza motivo

**Problema**: Modificare i parametri avanzati della curva (shoulder start, toe start, gamma) senza bisogno complica l'editing senza benefici.[^agx-guide]

**Soluzione**: Usa solo contrast, shoulder power e toe power. Passa ai parametri avanzati solo se questi non bastano.[^agx-guide]

## Scorciatoie da tastiera utili

| Scorciatoia | Azione |
|-------------|--------|
| **E** | Attiva/disattiva il modulo exposure |
| **Scroll del mouse** su un modulo | Regola il primo parametro visibile |
| **Ctrl + click destro** su uno slider | Reset del parametro al valore default |
| **Click destro** su slider di tonalità | Apre la ruota cromatica visuale[^dt54-update] |
| **Cmd/Ctrl + B** | Attiva la modalità *valutazione colore* (cornice grigia e bianca di riferimento) per giudicare luminosità e colore[^agx-guide] |

## Parametri di riferimento rapido

!!! note "Versione"
    Valori tratti da tutorial su darktable 5.4, quando i default erano contrast 2.80 e toe/shoulder power 1.55. In darktable 5.6 i default sono contrast 3.00, toe power 1.50, shoulder power 3.30: usa la tabella come direzione (più o meno contrasto/compressione), non come valori assoluti.

| Scenario | Contrast | Shoulder | Toe | Note |
|----------|----------|----------|-----|------|
| **Ritratto** | 2.80-3.50 | 1.55-2.00 | 1.55-2.00 | Toni pelle naturali |
| **Paesaggio** | 3.00-4.50 | 2.00-3.00 | 1.55-2.50 | Recupera cielo |
| **Tramonto** | 2.50-3.50 | 1.55-2.00 | 1.55-2.00 | Attenua blu/rossi |
| **Lowlight** | 2.50-3.50 | 2.00-2.50 | 1.50-2.00 | Regola le primarie |
| **B/N** | 3.00-4.00 | 1.55-2.00 | 1.55-2.00 | Poi desatura |
| **Alto contrasto** | 3.50-4.50 | 2.00-3.00 | 1.55-2.00 | Dragan effect[^dragan-effect] |

## Note sulla curva arancione

In AGX, quando una parte della curva tonale e' evidenziata in **giallo** (con un'icona di avviso accanto a shoulder power o toe power), significa che l'estremita' della curva e' "invertita":[^manual-agx]

- Shoulder/toe power in quel punto non hanno piu' effetto
- Il tooltip dell'icona suggerisce le azioni correttive
- Per rimediare, aggiusta il contrasto (o curve y gamma) in modo che la curva raggiunga il punto nero/bianco[^manual-agx]

## Walkthrough da video tutorial

### Esempio: Regolazione AGX per concerti notturni  
*Da [Lowlight photos in darktable](https://www.youtube.com/watch?v=O7wXgmQZqiU) (01:40–05:50)*  
1. Imposta `exposure = +1.000 EV` per illuminare i soggetti principali  
2. Nella scheda *settings*: imposta `white relative exposure = 5.93 EV`, `black relative exposure = -19.20 EV`  
3. Regola `shoulder power = 2.31` per proteggere le luci artificiali  
4. Imposta `toe power = 1.68` per preservare dettagli nelle ombre senza appiattirle  
5. Alza `preserve hue` (default 60%) per ripristinare parzialmente le tonalita' di input ed evitare hue shift nei colori saturi; non garantisce una conservazione completa del colore[^lowlight][^manual-agx]  

### Esempio: AGX per paesaggi con cielo nuvoloso  
*Da [Darktable landscape edit with AI](https://www.youtube.com/watch?v=OERXOFz9lEo) (02:20–05:00)*  
1. Usa `sigmoid` per il primo passaggio, poi sostituiscilo con `AGX`  
2. Imposta `dynamic range scaling = +10.00%` per margini di sicurezza  
3. Regola `pivot relative exposure = -0.00 EV` e `pivot target output = 18.00%`  
4. Aumenta `contrast = 3.00` per definizione senza alterare la curva S  
5. Usa `blue attenuation = 16.75%` e `blue rotation = -3.0°` per spostare i toni fuori dal gamut[^landscape]  

### Esempio: setup AgX per ritratti ad alta ISO  
*Da [The Dragan effect in darktable](https://www.youtube.com/watch?v=EuvG0lh8OB8) (00:00–01:50)*  
1. Verifica che il tone mapper sia AgX (preferenza *flusso di lavoro: scene-referred (AgX)*)  
2. Imposta `black relative exposure = -10.00 EV` e `dynamic range scaling = +10.00%`  
3. Il tutorial (darktable 5.4) usa `shoulder power = 1.55` e `toe power = 1.55` per equilibrio tonale  
4. Attiva `color calibration` → *CAT* → `detect from image surfaces` per bilanciamento preciso[^dragan-effect]  

## Domande frequenti

### Problema: AgX non viene applicato automaticamente  
AgX è un modulo (tone mapper), non un profilo colore: non compare nel menu dei profili di ingresso o di uscita. Per applicarlo di default, imposta `Preferences > Processing > auto-apply pixel workflow defaults` su `scene-referred (AgX)`[^discussion-pixls-54755]; in alternativa attivalo a mano dal gruppo dei moduli.  

### Problema: La curva tonale non si aggiorna in tempo reale  
Il grafico della sezione *show curve* non è interattivo: illustra soltanto l’effetto degli slider, quindi si aggiorna quando li muovi, non il contrario. Se non lo vedi, espandi la sezione *show curve*[^manual-agx]  

### Problema: Maschere parametriche non funzionano con AGX  
Le maschere parametriche richiedono che i moduli siano posizionati *prima* di AGX nella pipeline (es. `exposure`, `color equalizer`). Se applichi una maschera a un modulo *dopo* AGX, i valori tonali saranno già compressi e la maschera perderà precisione. Usa sempre `tone equalizer` o `color calibration` *prima* di AGX per mascherature precise[^discussion-pixls-54755]  

## Riferimenti visuali

![Interfaccia del modulo AgX in darktable](../images/ui-agx.png)
*Il modulo «AgX» nell'interfaccia di darktable (vista darkroom).*

## Fonti

[^agx-guide]: *[A guide to AGX in darktable](https://www.youtube.com/watch?v=iaZ2-QvOHyA)* -- A Dabble in Photography
[^lowlight]: *[Lowlight photos in darktable](https://www.youtube.com/watch?v=O7wXgmQZqiU)* -- A Dabble in Photography
[^landscape]: *[Landscape edit with AI](https://www.youtube.com/watch?v=OERXOFz9lEo)* -- A Dabble in Photography
[^pipeline-beginner]: *[The darktable pipeline for beginners](https://www.youtube.com/watch?v=1nPW6WPhhTo)* -- A Dabble in Photography
[^dt54-update]: *[darktable 5.4 NEW UPDATE!](https://www.youtube.com/watch?v=yiTqUgoWg6Q)* -- A Dabble in Photography
[^dt52-release]: *[New Release: darktable 5.2](https://www.youtube.com/watch?v=YcLJMaDbfRA)* -- A Dabble in Photography
[^dragan-effect]: *[The Dragan effect in darktable](https://www.youtube.com/watch?v=EuvG0lh8OB8)* -- A Dabble in Photography
[^manual-agx]: *darktable User Manual -- AgX*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/agx/)
[^manual-sigmoid]: *darktable User Manual -- Sigmoid*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/sigmoid/)
[^discussion-pixls-54755]: *[darktable 5.4 - A Introductory Beginner Workflow](https://discuss.pixls.us/t/darktable-5-4-a-introductory-beginner-workflow-and-interactive-walkthrough/54755)* -- discuss.pixls.us
