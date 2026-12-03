# Rotazione e prospettiva (rotate and perspective)

Il modulo **rotate and perspective** è lo strumento principale di darktable per la correzione geometrica avanzata: raddrizza orizzonti, corregge linee convergenti (effetto “palazzo che cade”), e applica trasformazioni di tipo *lens shift* ispirate agli obiettivi tilt-shift. Basato sull’algoritmo di Markus Hebel (*ShiftN*), opera in uno spazio scene-referred e supporta sia correzioni automatiche basate su rilevamento strutturale che interventi manuali precisi[^manual-48-rotate].

!!! info "I controlli prospettici sono nascosti per default"
    I controlli prospettici sono compressi sotto l’intestazione **perspective**, visibile solo dopo aver cliccato sul titolo del modulo. Questa scelta riflette il fatto che la rotazione è l’uso più comune, mentre la correzione prospettica richiede un workflow più articolato[^manual-48-rotate].

## Panoramica

Il modulo gestisce due tipi di trasformazioni distinte ma correlate:

1. **Rotazione**: correzione angolare intorno al centro dell’immagine, utile per orizzonti inclinati o composizioni non allineate.
2. **Correzione prospettica**: deformazione non lineare per rendere parallele linee che *dovrebbero* esserlo nella realtà (es. facciate di edifici, binari ferroviari). Questa operazione richiede:
   - Identificazione di strutture (linee verticali/orizzontali)
   - Fitting automatico dei parametri di trasformazione
   - Eventuale regolazione manuale dei risultati

Il vecchio modulo *crop and rotate* è deprecato: il manuale indica `rotate and perspective` per rotazione e correzione keystone (il ritaglio si fa con *crop*, il flip con *orientation*). Il modulo include *shear* e *lens shift* verticale/orizzontale[^manual-48-rotate].

## Flusso di lavoro consigliato

Il workflow ideale segue tre fasi sequenziali, con priorità alla precisione strutturale prima di ogni rotazione finale:

<svg class="pipe" viewBox="0 0 900 106" role="img" aria-label="1. Identifica strutture → 2. Adattamento automatico (fit) → 3. Rotazione finale + ritaglio automatico"><defs><marker id="pa-rotateperspective1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="144.0" y="47.4" text-anchor="middle">1. Identifica</text><text class="pipe-m" x="144.0" y="67.4" text-anchor="middle">strutture</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">2. Adattamento</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">automatico (fit)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Rotazione finale</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">+ ritaglio automatico</text><path class="pipe-arr" d="M278.0 53.0H314.0" marker-end="url(#pa-rotateperspective1)"/><path class="pipe-arr" d="M584.0 53.0H620.0" marker-end="url(#pa-rotateperspective1)"/></svg>

### Passo 1: Definizione delle strutture

Prima di qualsiasi correzione, devi fornire al modulo informazioni sulle linee che definiscono la geometria della scena. Tre metodi sono disponibili:

| Metodo | Come funziona | Quando usarlo | Note tecniche |
|--------|----------------|----------------|----------------|
| **Automatic detection** | Analisi automatica dell'immagine per rilevare e valutare gli elementi strutturali (linee) | Scene con chiare linee architettoniche (edifici, finestre, strade) | `Shift+click` applica un passo di contrast enhancement e `Ctrl+click` un passo di edge enhancement prima dell'analisi[^manual-48-rotate]. Linee verdi = verticali convergenti; blu = orizzontali convergenti. |
| **Draw structure lines** | Disegno manuale di linee con il mouse: trascina per creare segmenti | Strutture parziali o degradate (es. facciate parzialmente oscurate) | Le linee vengono classificate automaticamente come verticali (verdi) o orizzontali (blu). Più linee → migliore fitting[^manual-48-rotate]. |
| **Draw perspective rectangle** | Disegno di un rettangolo con angoli modificabili | Correzioni keystone precise (es. facciate frontali) | Gli angoli del rettangolo definiscono le linee da rendere parallele — analogo al comportamento del modulo *crop and rotate*[^manual-48-rotate]. |

### Passo 2: Adattamento automatico (Fit)

Una volta definite le strutture, clicca uno dei pulsanti **fit** per calcolare i parametri ottimali:

| Pulsante | Azione | Effetto pratico | Note |
|----------|--------|------------------|------|
| **Vertical** | `[icon-vertical]` | Applica solo `lens shift (vertical)` | Corregge linee cadenti (es. edifici fotografati dal basso) senza alterare l’orizzonte[^manual-48-rotate]. |
| **Horizontal** | `[icon-horizontal]` | Applica solo `lens shift (horizontal)` | Corregge linee che si allargano verso l’alto (es. soffitti, pavimenti) — raro ma utile in interni[^manual-48-rotate]. |
| **Both** | `[icon-both]` | Applica `lens shift (vertical)` + `lens shift (horizontal)` + `shear` | Correzione completa per immagini con convergenza su entrambi gli assi. Richiede `shear` per mantenere la coerenza geometrica[^manual-48-rotate]. |

!!! tip "Ctrl+click e Shift+click sui pulsanti fit"
    - `Ctrl+click`: applica **solo la rotazione**, ignorando il lens shift  
    - `Shift+click`: applica **solo il lens shift**, ignorando la rotazione  
    Questo ti permette di separare i due effetti per un controllo fine[^manual-48-rotate].

### Passo 3: Rotazione finale e ritaglio

Dopo il fitting, regola manualmente il parametro **rotation** per affinare l’allineamento (es. orizzonte perfetto). Infine, abilita **automatic cropping** per rimuovere i bordi neri creati dalla deformazione:

| Opzione | Comportamento | Valore tipico | Note |
|---------|----------------|----------------|------|
| **Largest area** | Ritaglia al massimo possibile, sacrificando il rapporto d’aspetto | Default per editing rapido | Produce il maggior numero di pixel utilizzabili[^manual-48-rotate]. |
| **Original format** | Mantiene il rapporto d’aspetto originale, centrando il ritaglio | Consigliato per stampa o pubblicazione | Puoi trascinare manualmente la regione di ritaglio dopo l’applicazione[^manual-48-rotate]. |

!!! warning "Problemi noti con auto-crop"
    Su alcune versioni (5.5.0+), `automatic cropping` può disabilitarsi automaticamente dopo una rotazione con click-drag, mostrando il messaggio *“automatic cropping failed”* nei log[^pixls-auto-crop]. Questo bug è documentato ma non ancora risolto. Soluzione immediata: riattivare manualmente la casella.

## Parametri principali

| Parametro | Range | Default | Descrizione |
|-----------|-------|---------|-------------|
| **rotation** | -180° a +180° | 0.00° | Angolo di rotazione intorno al centro. Il limite soft è ±10°: oltre, richiede click destro per inserimento manuale[^manual-48-rotate]. |
| **lens shift (vertical)** | cursore ±1.000 (fino a ±2 con inserimento manuale) | 0.000 | Correzione verticale (corregge la “caduta” delle linee). Per un risultato più naturale puoi correggere le distorsioni verticali all'80–90% anziché al massimo, riducendo il cursore dopo la correzione automatica[^manual-48-rotate]. |
| **lens shift (horizontal)** | cursore ±1.000 (fino a ±2 con inserimento manuale) | 0.000 | Correzione orizzontale: meno usato, utile per soffitti o pavimenti in interni. |
| **shear** | cursore ±0.2 (fino a ±0.5 con inserimento manuale) | 0.000 | Deformazione lungo una diagonale, necessaria quando si correggono contemporaneamente distorsioni verticali e orizzontali[^manual-48-rotate]. |
| **automatic cropping** | `off` / `largest area` / `original format` | `largest area` | Abilita il ritaglio automatico post-correzione. Fondamentale per evitare bordi neri[^manual-48-rotate]. |
| **lens model** | `generic` / `specific` | `generic` | Imposta i parametri ottici: `generic` assume 28mm su full-frame. `specific` richiede `focal length` e `crop factor` per maggiore accuratezza[^manual-48-rotate]. |
| **focal length** | 1–2000 mm (cursore 10–1000) | preso da EXIF (28 mm se assente) | Solo se `lens model = specific`. Valore predefinito estratto dai metadati RAW[^manual-48-rotate]. |
| **crop factor** | 0.5 – 10 (cursore 1–2) | 1.00 | Solo se `lens model = specific`. Cruciale per calcoli geometrici precisi[^manual-48-rotate]. |
| **aspect adjust** | 0.5 – 2 | 1.000 | Con `lens model = specific`, regolazione manuale del rapporto d’aspetto; utile per “de-comprimere” immagini anamorfiche[^manual-48-rotate]. |

## Workflow avanzato: correzione manuale e precisione

Per massimizzare il controllo, segui questo approccio iterativo:

1. **Attiva `show guides`**: visualizza griglie sovrapposte (regola dei terzi, spirale aurea) per valutare l’allineamento visivo[^manual-48-rotate].
2. **Usa il click-drag per rotazione**: con il modulo attivo, clic destro + trascina su qualsiasi punto dell’immagine per disegnare una linea orizzontale/verticale. La rotazione viene adattata in tempo reale per renderla parallela al bordo dell’immagine[^manual-48-rotate].
3. **Modifica le linee disegnate**: puoi rientrare nella modalità di disegno per modificare le linee in qualsiasi momento; al termine, riseleziona un'icona *fit* per completare il processo.
4. **Verifica con zoom 100%**: le deformazioni prospettiche sono critiche nei dettagli. Controlla sempre bordi, finestre, cornici a ingrandimento massimo.

!!! tip "Perché non usare solo crop and rotate?"
    Il modulo *crop and rotate* è deprecato dalla 3.8 e non va usato per nuove modifiche: `rotate and perspective` ne è il sostituto per rotazione e correzione prospettica. È indispensabile per architettura, interior design e fotografia tecnica dove la precisione geometrica è prioritaria[^manual-48-rotate].

## Esempi pratici da tutorial video

### Esempio: correzione prospettica su edificio curvo (CCTV Tower)
*Da [ENG] darktable Full edit #1 (min. 7:20)*[^yt-full-edit]  
1. Apri l’immagine di un edificio curvo (es. CCTV Tower di Pechino) con evidente convergenza verticale.  
2. Attiva `rotate and perspective`, clicca su **structure** → **draw structure lines**, quindi disegna 6–8 linee verticali lungo i bordi degli edifici.  
3. Clicca il pulsante **Vertical** (icona verde): `lens shift (vertical)` si imposta automaticamente a `+0.317`.  
4. Regola manualmente `rotation` a `+0.14°` per allineare l’orizzonte.  
5. Abilita `automatic cropping` → `original format`, quindi trascina la regione di ritaglio per includere il tetto senza tagliare i dettagli laterali[^yt-full-edit].

### Esempio: correzione di una facciata frontale con rettangolo prospettico
*Da [ENG] darktable 3.8 What is new? (min. 2:15)*[^yt-38]  
1. Attiva `rotate and perspective`, clicca su **structure** → **draw perspective rectangle**.  
2. Disegna un rettangolo che racchiuda la facciata: posiziona i 4 angoli sui bordi superiori/inferiori e sinistri/destri della struttura.  
3. Clicca **Both**: `lens shift (vertical)` = `+0.241`, `lens shift (horizontal)` = `-0.089`, `shear` = `+0.102`.  
4. Attiva `show guides` e seleziona **grid** → **rule of thirds** per allineare visivamente la composizione.  
5. Disattiva `automatic cropping`, verifica i bordi con zoom 100%, quindi riattivalo solo alla fine[^yt-38].

### Esempio: correzione di interni con convergenza orizzontale
*Da [ENG] Lowlight photos in darktable (min. 12:45)*[^yt-lowlight]  
1. Carica un’immagine di un soffitto con linee che divergono verso l’alto (convergenza orizzontale).  
2. Attiva `structure` → **automatic detection**, poi `Ctrl+click` sul pulsante **get structure** per applicare edge enhancement.  
3. Clicca **Horizontal**: `lens shift (horizontal)` = `-0.173` (valore negativo perché le linee divergono verso l’alto).  
4. Aumenta leggermente `shear` a `+0.042` per bilanciare la deformazione e preservare la proporzione delle finestre.  
5. Usa `rotation` a `-0.32°` per correggere un leggero inclinamento residuo dell’asse centrale[^yt-lowlight].

## Domande frequenti

### Problema: `automatic cropping` si disattiva dopo una rotazione con click-drag
Questo comportamento è documentato come bug in darktable 5.5.0+. Il sistema interpreta erroneamente la rotazione interattiva come un’operazione che invalida la regione di ritaglio calcolata. La soluzione è riattivare manualmente la casella `automatic cropping` dopo ogni modifica interattiva[^pixls-auto-crop].

### Problema: il rilevamento automatico non trova linee sufficienti su immagini con poca texture
Applica `Shift+click` sul pulsante **get structure**, che esegue un contrast enhancement preliminare, oppure combina `Shift+click` e `Ctrl+click` per attivare sia contrast che edge enhancement. In casi estremi, passa al disegno manuale con **draw structure lines**, tracciando almeno 5 linee per asse[^manual-48-rotate].

### Problema: l'immagine sembra innaturale dopo una correzione forte del lens shift
Il manuale suggerisce di correggere le distorsioni verticali all'80–90% anziché al massimo: dopo la correzione automatica, riduci il cursore di `lens shift (vertical)` e, se serve, regola `shear`[^manual-48-rotate].

## Consigli operativi

- **Non esagerare con il lens shift**: per un risultato più naturale correggi all'80–90% anziché al massimo[^manual-48-rotate].
- **Usa `lens model = specific` per fotografia professionale**: inserisci manualmente lunghezza focale e crop factor (es. `24mm`, `1.5` per APS-C) per migliorare la precisione del fitting, soprattutto con obiettivi grandangolari[^manual-48-rotate].
- **Disattiva `automatic cropping` durante il fitting**: abilitalo solo alla fine, per poter valutare l’intera immagine deformata prima del ritaglio definitivo.
- **Salva preset per scenari ricorrenti**: crea preset con `lens model = specific` + `focal length` preimpostato per il tuo obiettivo fisso (es. “24mm Architectural”).

### Preset built-in del modulo

Il modulo non include preset preconfigurati nel codice sorgente di darktable 5.6.2.

## Riferimenti visuali

![Interfaccia del modulo rotate and perspective (Rotazione e prospettiva) in darktable](../images/ui-rotate-perspective.png)
*Il modulo «rotate and perspective» (Rotazione e prospettiva) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- [darktable User Manual — rotate and perspective](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/rotate-perspective/) — Documentazione ufficiale completa[^manual-48-rotate]
- [Auto-crop from 'rotate and perspective' being disabled](https://discuss.pixls.us/t/auto-crop-from-rotate-and-perspective-being-disabled/57031) — Discussione tecnica su bug noti in dt 5.5+[^pixls-auto-crop]
- [ENG] darktable Full edit #1 — Esempio pratico di correzione prospettica su edificio urbano (min. 7:20)[^yt-full-edit]
- [ENG] darktable 3.8 What is new? — Spiegazione della riorganizzazione logica dei moduli *Crop*, *Rotate*, *Perspective*[^yt-38]

## Fonti

[^manual-48-rotate]: darktable user manual - rotate and perspective, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/rotate-perspective/#
[^pixls-auto-crop]: Auto-crop from 'rotate and perspective' being disabled - darktable - discuss.pixls.us, https://discuss.pixls.us/t/auto-crop-from-rotate-and-perspective-being-disabled/57031
[^yt-full-edit]: [ENG] darktable Full edit #1, https://www.youtube.com/watch?v=DzdGL30lYjU (min. 7:20)
[^yt-38]: [ENG] darktable 3.8 What is new?, https://www.youtube.com/watch?v=5smugZ5pXN0 (min. 1:00–4:00)
[^yt-lowlight]: [ENG] Lowlight photos in darktable, https://www.youtube.com/watch?v=O7wXgmQZqiU (min. 12:45)
