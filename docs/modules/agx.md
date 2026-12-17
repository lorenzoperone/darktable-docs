# AgX

Il modulo **AGX** e' un tone mapper ispirato all'AgX di Blender: deriva dalla display transform omonima di T. J. Sobotka, Eary_Chow, Sakari Kapanen e altri. Il suo punto di forza e' una gestione del colore avanzata (le *primarie*) che garantisce un aspetto naturale, simile alla pellicola, evitando la sovrasaturazione tipica dei tone mapper piu' semplici. Si affianca a Filmic RGB e Sigmoid per la compressione tonale scene-referred.[^agx-guide][^manual-agx]

!!! info "Applicare AGX automaticamente"
    Puoi attivare AGX in automatico sulle nuove immagini impostando `preferences > processing > auto-apply pixel workflow defaults` su `scene-referred (AgX)`: viene cosi' applicato il preset *scene-referred default*.[^manual-agx]

## Panoramica

AGX gestisce due aspetti fondamentali in un unico modulo:

1. **Compressione tonale** (scheda *settings*) -- comprime l'ampia gamma dinamica del RAW nel range visualizzabile dello schermo
2. **Gestione del colore** (scheda *primaries*) -- controlla attenuazione e rotazione delle primarie prima della curva, e purity boost e reverse rotation dopo la compressione[^manual-agx]

AGX gestisce la saturazione con un approccio filmico: i colori molto luminosi si desaturano naturalmente.[^manual-agx] Le primarie servono a prevenire il cosiddetto effetto "**Notorious 6**": con una semplice curva per canale, gli oggetti colorati tendono a spostarsi verso colori primari o secondari puri e innaturali al crescere dell'intensita'.[^manual-agx]

## Flusso di lavoro consigliato

Il flusso di lavoro tipico con AGX si articola in tre fasi:[^agx-guide]

<svg class="pipe" viewBox="0 0 900 106" role="img" aria-label="1. Esposizione → 2. AGX (compressione tonale) → 3. Bilanciamento colore RGB"><defs><marker id="pa-agx1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="144.0" y="57.4" text-anchor="middle">1. Esposizione</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">2. AGX</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">(compressione tonale)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Bilanciamento</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">colore RGB</text><path class="pipe-arr" d="M278.0 53.0H314.0" marker-end="url(#pa-agx1)"/><path class="pipe-arr" d="M584.0 53.0H620.0" marker-end="url(#pa-agx1)"/></svg>

!!! tip "Regola d'oro: esponi prima, comprimi dopo"
    Imposta **sempre** l'esposizione globale *prima* di toccare AGX. Il tone mapper lavora sui dati gia' esposti; se l'esposizione e' sbagliata, nessun parametro di AGX potra' recuperare la situazione.[^agx-guide]

### Passo 1: Read exposure e Auto tune levels

Nella sezione *input exposure range* ci sono due strumenti per impostare i punti di bianco e nero:[^manual-agx]

- **Read exposure** (pulsante con l'icona della fotocamera; tooltip: «read exposure from metadata and exposure module»): *non* analizza il contenuto dell'immagine, ma stima *white* e *black relative exposure* dalle impostazioni del modulo *exposure* (compensazione di esposizione in camera, preservazione delle alte luci in camera se supportata da darktable, regolazioni manuali). Se ci sono piu' istanze di *exposure* legge la prima istanza attiva e non mascherata (se sono tutte mascherate, la prima). Ha senso solo se *exposure* precede AgX nella pipeline (il caso normale). Il meccanismo e' simile a quello di filmic rgb, ma qui non e' applicato automaticamente.
- **Auto tune levels**: *non* e' un pulsante ma un **picker** (icona selettore): lo attivi e campioni un'area dell'immagine; imposta insieme *white* e *black relative exposure* (equivale a usare entrambi i picker dei due slider).[^manual-agx]

In entrambi i casi il risultato dipende da quanto l'esposizione globale e' gia' stata regolata.[^manual-agx]

### Passo 2: Contrasto

Il parametro **Contrast** imposta la pendenza della curva nel punto pivot (valore scalato internamente per mantenere coerente il contrasto di output):[^manual-agx]

- **Default**: 3.00 in darktable {{ dt_version }} (i tutorial su darktable 5.4 partono da 2.80)
- **Aumenta** per piu' impatto visivo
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

Gli intervalli sono quelli del sorgente di darktable 5.6.2: *hard* e' il limite assoluto accettato dal parametro, *soft* e' l'estensione del cursore (puoi superarla digitando il valore a mano, fino al limite hard).[^manual-agx]

| Parametro | Intervallo (hard) | Cursore (soft) | Default | Descrizione |
|-----------|-------------------|----------------|---------|-------------|
| **White relative exposure** | 0.1 - 20 EV | 1 - 10 EV | +6.50 EV | Punto bianco: ogni valore sopra viene troncato a 1. Ha un picker.[^manual-agx] |
| **Black relative exposure** | -20 - -0.1 EV | -20 - -1 EV | -10.00 EV | Punto nero: ogni valore sotto viene troncato a 0. Ha un picker.[^manual-agx] |
| **Dynamic range scaling** | -50% - +200% | fino a +50% | +10.00% | Margine di sicurezza applicato quando si usano i picker per white e black relative exposure.[^manual-agx] |
| **Pivot relative exposure** | non verificato | non verificato | +0.00 EV | Valore di input del pivot (punto di massimo contrasto), in EV rispetto al grigio medio. Ha un picker che regola solo questo slider.[^manual-agx] |
| **Pivot target output** | 0% - 100% | = hard | 18.00% | Valore lineare di output del pivot; 18% e' il grigio medio. Ha un picker che regola input e output del pivot.[^manual-agx] |
| **Contrast** | 0.1 - 10 | 0.1 - 5 | 3.00 | Pendenza della curva nel pivot.[^manual-agx] |
| **Shoulder power** | 0 - 10 | 1 - 5 | 3.30 | Quanto in fretta il contrasto cala verso il bianco.[^manual-agx] |
| **Toe power** | 0 - 10 | 1 - 5 | 1.50 | Quanto in fretta il contrasto cala verso il nero.[^manual-agx] |

!!! note "Pivot relative exposure"
    Nel sorgente il parametro e' memorizzato come posizione 0-1 sull'asse x (default 0.606), mentre nell'interfaccia e' mostrato in EV rispetto al grigio medio (default +0.00 EV): per questo l'intervallo mostrato dallo slider non e' riportato qui.

## Parametri avanzati della curva

Espandendo la sezione *Advanced Curve Parameters*, si trovano controlli aggiuntivi:[^agx-guide]

| Parametro | Funzione | Quando usarlo |
|-----------|----------|---------------|
| **Shoulder start** | Punto in cui finisce il tratto lineare e inizia la spalla (0 - 100%, default 0%: la transizione parte dal pivot). Valori alti spingono la transizione verso target white e possono troncare le alte luci | Per ritardare la compressione delle luci[^manual-agx] |
| **Toe start** | Punto in cui finisce il tratto lineare e inizia il piede (0 - 100%, default 0%). Valori alti spingono la transizione verso target black e possono troncare le ombre | Per ritardare la compressione delle ombre[^manual-agx] |
| **Target white** | Limite superiore a cui converge la curva, relativo al picco di output (hard 20 - 100%, cursore 50 - 100%) | Default 100%. Abbassalo per limitare la luminanza massima di output.[^manual-agx] |
| **Target black** | Limite inferiore a cui converge la curva (hard 0 - 15%, cursore 0 - 2.5%, default 0%) | Alzalo per un look "pellicola sbiadita", simile a *lift* nella sezione *look* o al *global offset* di color balance rgb[^manual-agx] |
| **Curve Y gamma** | Sposta la rappresentazione del pivot sull'asse y senza cambiarne la luminanza di output (default 2.2, hard 0.01 - 100, cursore 1 - 5; parametro interno, non deve coincidere col gamma del display) | Serve a mantenere la forma a S della curva, cosi' che shoulder/toe power restino efficaci. Disabilitato se e' attiva *keep the pivot on the diagonal*.[^manual-agx] |

!!! warning "Parametri da non toccare (di solito)"
    Consiglio prudenziale, non una prescrizione del manuale:

    - **Dynamic range scaling** -- e' solo un margine di sicurezza per i picker[^manual-agx]
    - **Target white/black** estremi -- possono dare un effetto sbiadito o limitare la gamma tonale[^manual-agx]
    - **Parametri avanzati della curva** -- usa solo se shoulder/toe non sono sufficienti

### Sezione look

I controlli *look* agiscono dopo il tone mapping: sono operazioni display-referred e possono causare clipping, quindi usali con attenzione.[^manual-agx]

| Parametro | Hard | Cursore | Default | Descrizione |
|-----------|------|---------|---------|-------------|
| **Slope** | 0 - 10 | 0 - 2 | 1.00 | Moltiplica i valori di output; il nero non e' influenzato. Sopra 1 schiarisce e aumenta il contrasto, sotto 1 scurisce e riduce il contrasto.[^manual-agx] |
| **Lift** | -1 - +1 | -0.5 - +0.5 | 0.00 | Sposta i valori verso l'alto o il basso; agisce pienamente solo sui neri, con effetto decrescente sui toni piu' chiari. I bianchi non cambiano se slope e' 1. Valori negativi schiacciano le ombre, positivi danno un look sbiadito.[^manual-agx] |
| **Brightness** | 0 - 100 | 0 - 2 | 1.00 | Funzione di potenza (gamma): nero e bianco non cambiano. Sopra 1 alza i mezzitoni e apre le ombre, sotto 1 scurisce i mezzitoni e comprime le ombre.[^manual-agx] |
| **Saturation** | 0 - 1000% | 0 - 200% | 100% | Regola il chroma dell'immagine; 0 rende l'immagine monocromatica.[^manual-agx] |
| **Preserve hue** | 0 - 100% | = hard | 60% | A 0% restano gli spostamenti di colore causati dalla curva per canale (verso primari e secondari nelle alte luci); alzandolo si ripristinano in parte o del tutto le tonalita' di input. Le tonalita' dipendono anche dalle manipolazioni delle primarie prima e dopo la curva.[^manual-agx] |

## Preset

I preset integrati nel sorgente di darktable 5.6.2 sono questi (nomi esatti):[^manual-agx]

| Preset | Note |
|--------|------|
| **unmodified base primaries** | Primarie non modificate (attenuazioni e rotazioni a zero): punto di partenza neutro, senza le primarie tarate degli altri preset |
| **blender-like\|base** | Basato sull'AgX di Blender; contrast 2.454, shoulder power 1.5, curve y gamma 2.4 |
| **blender-like\|punchy** | Variante piu' contrastata e colorata del precedente (nel sorgente: brightness 0.5487, saturation 140%) |
| **sigmoid-like\|default** | Curva abbinata a quella di sigmoid (contrast 3.07, toe power 1.40, shoulder power 3.71) con le primarie "blender-like" e preserve hue 100% |
| **sigmoid-like\|smooth** | Come sopra con primarie *smooth*, preserve hue 0%, master purity boost 0%, master rotation reversal 100% |
| **scene-referred default** | Creato solo quando la preferenza del flusso di lavoro e' `scene-referred (AgX)`; si applica automaticamente alle immagini RAW |
| **smooth** | Basato sul preset *smooth* di sigmoid; master purity boost 0%, master rotation reversal 100% |

!!! note "Discrepanza nei nomi"
    Il manuale 5.6 nel flusso di lavoro consigliato cita i preset `blender-like|base` e `smooth|base`; nel sorgente 5.6.2 il secondo non esiste con quel nome: i preset in stile sigmoid si chiamano `sigmoid-like|default`, `sigmoid-like|smooth` e `smooth`. Qui si usano i nomi del sorgente.

Per i preset *blender-like* e *scene-referred default* il manuale spiega che master purity boost e' 100% e master rotation reversal 0%: gli slider di reverse rotation per canale sono impostati per l'inversione completa ma non hanno effetto finche' non alzi il master. Nei preset *smooth* e' il contrario (master purity boost 0%, master rotation reversal 100%).[^manual-agx]

!!! warning "Primarie dei preset"
    Tutti i preset, tranne *unmodified base primaries*, hanno primarie accuratamente tarate: all'inizio conviene affidarsi a quei valori. Modificarle, secondo gusto o per luci particolari (LED, luci da palco), e' un uso avanzato. Senza la modalita' di elaborazione *high quality* l'effetto delle primarie non si valuta correttamente, soprattutto con colori molto saturi e luci a spettro stretto come i LED.[^manual-agx]

## Gestione del colore in AGX

La seconda faccia di AGX e' la gestione cromatica[^manual-agx], accessibile dalla scheda *primaries* del modulo stesso (non da *color calibration*, che non ha questi parametri).

### Attenuazione delle primarie (Before Tone Mapping)

Prima della compressione tonale, puoi desaturare selettivamente i canali RGB:[^manual-agx]

| Parametro | Funzione | Intervallo |
|-----------|----------|------------|
| **Red / Green / Blue attenuation** | Quantita' di desaturazione applicata alla primaria: regola la velocita' con cui il colore tende al bianco al crescere dell'intensita'. Valori bassi: spostamento piu' lento e variazioni di tonalita' piu' marcate, con rischio di artefatti[^manual-agx] | 0-99% (limite hard, default 0%)[^src-agx] |
| **Red / Green / Blue rotation** | Ruota l'angolo di tonalita' della primaria, cioe' la direzione dello spostamento di tonalita' al variare dell'intensita'[^manual-agx] | da -30° a +30° (±0,5236 rad, limite hard, default 0°)[^src-agx] |

Il sorgente 5.6.2 definisce questi intervalli come limiti hard dei parametri; per gli slider di attenuazione e rotazione non risulta impostato un intervallo soft piu' stretto.[^src-agx] Non ci sono valori «tipici» verificati: parti dai preset, che hanno primarie tarate, e modifica con piccoli passi valutando il risultato.[^manual-agx]

!!! tip "Perche' attenuare prima del tone mapping"
    I colori troppo saturi e luminosi vengono troncati a valori massimi sullo schermo (clipping cromatico). Attenuandoli *prima* della compressione, li porti in uno "spazio sicuro" dove il tone mapper puo' gestirli correttamente.

### Recupero della purezza (After Tone Mapping)

Dopo la compressione, puoi recuperare la vividezza cromatica persa:[^manual-agx]

| Parametro | Funzione | Quando usarlo |
|-----------|----------|---------------|
| **Reverse all** / **Set from above** | *Reverse all* imposta il processing come se i master reversal fossero al 100% e i purity boost uguali alle attenuazioni; *Set from above* copia i valori dalla sezione *before tone mapping* e lascia gli slider regolabili | Per semplificare l'interfaccia o come punto di partenza[^manual-agx] |
| **Master purity boost** | Moltiplicatore globale dei purity boost per canale | Per aumentare o ridurre in blocco il loro effetto[^manual-agx] |
| **Red/Green/Blue purity boost** | Ripristina la purezza cromatica dopo la curva | Piu' colore, ma con artefatti se esagerato; combinato con l'attenuazione desatura selettivamente le luci[^manual-agx] |

### Reversals (inversioni)

I controlli *reversal* permettono di "tornare indietro" parzialmente sulle correzioni applicate:[^manual-agx]

| Parametro | Funzione |
|-----------|----------|
| **Master rotation reversal** | Moltiplicatore globale delle reverse rotation per canale |
| **Red/Green/Blue reverse rotation** | Inverte, in parte o del tutto, gli spostamenti di tonalita' introdotti dalle rotazioni delle primarie (soprattutto in ombre e mezzitoni) |

!!! info "Come funzionano le reversals"
    Le reverse rotation possono invertire solo in parte gli spostamenti di tonalita' (quelle sulle luci dovuti al "Notorious 6" non vengono recuperati del tutto); per la saturazione si usano invece i purity boost.[^manual-agx]

## Uso della pipetta (eyedropper)

AGX offre picker per impostare automaticamente i parametri (il pulsante *read exposure* non e' un picker: vedi sopra):[^manual-agx]

| Strumento | Cosa fa | Come usarlo |
|-----------|---------|-------------|
| **Auto tune levels** | Picker: imposta insieme white e black relative exposure dall'area campionata | Attivalo e campiona l'immagine dopo aver regolato l'esposizione[^manual-agx] |
| **Picker di white / black relative exposure** | Impostano singolarmente punto bianco e nero | Campiona un'area dell'immagine[^manual-agx] |
| **Picker del pivot** | Quello accanto a *pivot relative exposure* regola solo l'input del pivot; quello accanto a *pivot target output* regola input e output, cercando di mantenere la luminosita' media della zona | Usalo su una zona uniforme del soggetto[^manual-agx] |

!!! tip "Tecnica del rettangolo"
    Per risultati piu' prevedibili usa i picker su aree uniformi: transizioni tonali improvvise nell'area selezionata fanno variare molto i valori medi, quindi pivot input e output.[^manual-agx]

## Casi d'uso pratici

Le indicazioni che seguono sono qualitative: il manuale e i sorgenti non prescrivono valori per genere fotografico. Parti da un preset (*scene-referred default*) e correggi guardando l'immagine; le procedure sul flusso (esposizione, punti bianco/nero, pivot) sono quelle descritte sopra.[^manual-agx]

### Ritratti

1. **Esposizione**: regola per esporre correttamente il volto.
2. **Auto tune levels** (picker) per impostare i punti bianco e nero.
3. **Contrasto**: ritocca con moderazione, osservando la pelle.
4. **Shoulder power**: se le alte luci della pelle si appiattiscono, riduci o aumenta con piccoli passi e verifica che non compaia l'avviso di curva invertita.[^manual-agx]
5. **Picker del pivot** su una zona uniforme del volto.[^manual-agx]

!!! tip "Toni della pelle"
    Se la pelle risulta troppo satura, riduci la saturazione dei rossi/arancioni con *color equalizer* o *color balance rgb* dopo il tone mapper (da verificare sulla pagina del modulo scelto).

### Paesaggi

1. **Exposure**: esponi per le alte luci, per proteggere il cielo.
2. **Auto tune levels**.
3. **Contrasto**: aumenta gradualmente; i paesaggi tollerano in genere piu' contrasto dei ritratti.
4. **Shoulder power** e **toe power**: regola gradualmente e controlla la curva con *show curve* finche' non compare l'avviso di curva invertita.[^manual-agx]
5. **Pivot**: campiona sulla zona principale della scena.[^manual-agx]

!!! tip "Maschere parametriche"
    Per paesaggi complessi puoi usare istanze multiple di *exposure* con maschere per lavorare separatamente su cielo, terreno e soggetti.

### Tramonti

I colori molto saturi e luminosi sono il caso in cui le primarie contano di piu':

1. **Exposure**: esponi per il cielo.
2. **Auto tune levels**.
3. **Attenuazione delle primarie**: parti dai preset; se i colori saturi si appiattiscono o mostrano artefatti, modifica gradualmente attenuazione e rotazione dei canali interessati.[^manual-agx]
4. **Purity boost** (per canale o master): aumenta per recuperare vividezza in ombre e mezzitoni dopo la compressione; le alte luci vengono comunque desaturate dalle curve per canale.[^manual-agx]
5. **Preserve hue** (sezione *look*) controlla quanto spostamento «Notorious 6» consentire: utile per ottenere tramonti arancioni invece che rosa.[^manual-agx]

#### Esempio: il sole nell'inquadratura

Con il sole in campo la gamma dinamica della scena supera di molto quella che la curva può comprimere senza perdite: si sceglie quanta parte del disco e dell'alone portare al bianco e quanto scure lasciare le sagome. Lo fanno i due estremi dell'intervallo di AgX: tutto ciò che sta sopra *white relative exposure* diventa bianco, tutto ciò che sta sotto *black relative exposure* diventa nero.[^manual-agx]

Nel confronto, uno sviluppo reale di un tramonto tra i pioppi in controluce:

- **default** (+6,50 / −10,00 EV): il sole resta un disco arancione con poco bianco, ma l'intera scena è scura e chiusa;
- **solo il bianco abbassato** a +3,69 EV: l'immagine si schiarisce tutta, il cielo si sbiadisce e l'area bianca attorno al sole si allarga;
- **bianco e nero stretti insieme** (+3,69 / −7,12 EV, la scelta dell'autore): alzare il nero riporta profondità alle sagome e ricompatta il cielo; il sole resta bianco ma con un alone contenuto.

--8<-- "snippets/esempio-agx-sole.md"

!!! tip "Come arrivarci sulla tua foto"
    Parti dai picker di *white* e *black relative exposure* (o da *auto tune levels*), poi correggi a occhio: abbassa il bianco finché il cielo attorno al sole ha la luminosità che vuoi, e alza il nero (verso lo zero) finché le sagome sono abbastanza scure. Ogni spostamento cambia anche i mezzitoni: ricontrolla il pivot e il contrasto.[^manual-agx]

### Scene in scarsa luce (Lowlight)

1. **Exposure**: aumenta fino a ottenere una lettura corretta dei soggetti.
2. **Auto tune levels** (o *read exposure*) per i punti bianco/nero; con ISO alti il nero relativo molto basso include piu' rumore: valuta il risultato a schermo.
3. **Shoulder power**: proteggi le luci artificiali controllando la curva.
4. **Primarie**: per dominanti cromatiche di luci artificiali, lavora sulla scheda *primaries*.[^manual-agx]
5. **Color balance rgb** (scheda *4 ways*) per il color grading di ombre e luci.

### Effetto Dragan (ritratti drammatici)

Look ad alto contrasto in stile Andrzej Dragan, ottenuto con una procedura manuale, non con un controllo di AGX. Schema generale:

1. Elaborazione base con AGX.
2. Duplica l'immagine.
3. Sulla duplicata: converti in bianco e nero.
4. Applica una sfocatura (modulo *blur*).
5. *composite*: sovrapponi la duplicata all'originale.
6. Regola l'opacita' del composite per controllare l'intensita'.

!!! info "Il modulo composite"
    Il modulo *composite* sovrappone un'altra immagine gia' elaborata (qui la duplicata), con controlli di opacita', rotazione, scala, allineamento e spostamento. Dell'immagine sovrapposta viene calcolata solo la parte di pixelpipe fino a composite, e viene importata a 8 bit: vedi [composite](composite.md). I parametri esatti della procedura (raggio, opacita') non sono verificati: da verificare.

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
    - **Filmic RGB**: tone mapper alternativo con controlli propri su curva e latitudine; vedi la sua pagina.

!!! danger "Usa un solo tone mapper alla volta"
    AGX e' un tone mapper: di norma si abilita un solo tone mapper per immagine (AGX, Sigmoid o Filmic RGB).[^manual-agx][^manual-sigmoid]

## Errori comuni e come evitarli

### 1. Non regolare l'esposizione prima di AGX

**Problema**: AGX applicato a un'immagine sotto/sovraesposta produce risultati scadenti.

**Soluzione**: Sempre il modulo *Exposure* prima, poi *read exposure* o il picker *auto tune levels* in AGX.[^manual-agx]

### 2. Contrast troppo alto

**Problema**: Se il contrasto complessivo non e' adeguato al range impostato, le estremita' della curva possono "invertirsi" e shoulder/toe power smettono di avere effetto (icona di avviso accanto agli slider, curva evidenziata in giallo).[^manual-agx]

**Soluzione**: Regola contrasto e *curve y gamma* (o attiva *keep the pivot on the diagonal*) finche' l'avviso scompare. Lo slider del contrasto ha cursore 0.1 - 5 (limite hard 10).[^manual-agx]

### 3. Ignorare l'attenuazione delle primarie

**Problema**: Colori molto saturi (tramonti, luci al neon) possono dare artefatti o perdere dettaglio.

**Soluzione**: Regola attenuazione e rotazione delle primarie *prima* del tone mapping (limite hard 0-99% per l'attenuazione, ±30° per la rotazione)[^src-agx], poi recupera vividezza con i *purity boost*.[^manual-agx]

### 4. Pivot mal posizionato

**Problema**: Il pivot di default potrebbe non corrispondere al soggetto principale.[^manual-agx]

**Soluzione**: Usa il picker del pivot su una zona uniforme dell'immagine che deve avere il massimo contrasto.[^manual-agx]

### 5. Dynamic range scaling aggressivo

**Problema**: Il dynamic range scaling e' un margine di sicurezza applicato quando si usano i picker per white e black relative exposure; un valore poco adatto sposta quei punti e puo' far perdere dettaglio.[^manual-agx]

**Soluzione**: Il default +10% va bene per la maggior parte dei casi; dopo i picker puoi comunque correggere a mano white e black relative exposure.[^manual-agx]

### 6. Target black troppo alto

**Problema**: Alzare troppo il target black crea un effetto "sbiadito" innaturale (lo slider ha cursore 0 - 2.5%, limite hard 15%).[^manual-agx]

**Soluzione**: Se vuoi l'effetto pellicola, alza il target black gradualmente restando nel campo del cursore e valuta il risultato.[^manual-agx]

### 7. Curve avanzata senza motivo

**Problema**: Modificare i parametri avanzati della curva (shoulder start, toe start, gamma) senza bisogno complica l'editing senza benefici.

**Soluzione**: Usa solo contrast, shoulder power e toe power. Passa ai parametri avanzati solo se questi non bastano.

## Scorciatoie da tastiera utili

| Scorciatoia | Azione |
|-------------|--------|
| **E** | Attiva/disattiva il modulo exposure |
| **Scroll del mouse** su un modulo | Regola il primo parametro visibile |
| **Ctrl + click destro** su uno slider | Reset del parametro al valore default |
| **Click destro** su slider di tonalità | Apre la ruota cromatica visuale |
| **Cmd/Ctrl + B** | Attiva la modalità *valutazione colore* (cornice grigia e bianca di riferimento) per giudicare luminosità e colore |

## Note sulla curva evidenziata in giallo

In AGX, quando una parte della curva tonale e' evidenziata in **giallo** (con un'icona di avviso accanto a shoulder power o toe power), significa che l'estremita' della curva e' "invertita":[^manual-agx]

- Shoulder/toe power in quel punto non hanno piu' effetto
- Il tooltip dell'icona suggerisce le azioni correttive
- Per rimediare, aggiusta il contrasto (o curve y gamma) in modo che la curva raggiunga il punto nero/bianco[^manual-agx]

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
[^manual-agx]: *darktable User Manual -- AgX*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/agx/)
[^src-agx]: Sorgente darktable `release-5.6.2`, `src/iop/agx.c` (parametri `red/green/blue_inset` e `*_rotation`: `$MIN`/`$MAX`).
[^manual-sigmoid]: *darktable User Manual -- Sigmoid*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/sigmoid/)
[^discussion-pixls-54755]: *[darktable 5.4 - A Introductory Beginner Workflow](https://discuss.pixls.us/t/darktable-5-4-a-introductory-beginner-workflow-and-interactive-walkthrough/54755)* -- discuss.pixls.us
