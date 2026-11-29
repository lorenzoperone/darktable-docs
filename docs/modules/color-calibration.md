# Calibrazione colore (color calibration)

Il modulo **Color Calibration** esegue l'adattamento cromatico usando il modello **CAT16** (Chromatic Adaptation Transform). Lavora in coppia con il modulo *white balance* (non lo sostituisce): il bilanciamento del bianco esegue una correzione tecnica iniziale, mentre *color calibration* calcola un bilanciamento percettivamente più accurato dopo l’applicazione del profilo colore di input[^manual].

## Approccio a due stadi

| Stadio | Modulo | Funzione |
|--------|--------|----------|
| 1 | **White Balance** | Lasciare su *Camera Reference* — esegue un bilanciamento tecnico piatto (grigi sotto illuminante D65 resi acromatici) e rende più accurato il demosaic[^manual] |
| 2 | **Color Calibration** (tab CAT) | Adattamento cromatico percettivo reale, basato sul modello CAT16 e sull’illuminante effettivo della scena[^manual] |

> *[…] the white balance module makes some initial adjustments (required for the demosaic module to work effectively), and the color calibration module then calculates a more perceptually-accurate white balance after the input color profile has been applied.*[^manual]

Questo flusso è fondamentale: il modulo **White Balance** opera *prima* del profilo colore di input e serve esclusivamente a stabilizzare il processo di demosaic; **Color Calibration**, invece, agisce *dopo* il profilo e calcola un adattamento fisicamente coerente con le proprietà dell’illuminante reale — non una semplice correzione RGB fissa[^manual]. Perché il modulo funzioni in modo prevedibile, i coefficienti RGB del modulo *White Balance* devono essere accurati; alcuni sensori possono richiedere piccole correzioni in quel modulo, e in tal caso gli avvisi del modulo possono essere ignorati[^manual].

!!! tip "Workflow moderno abilitato"
    Attivare `Preferences > Processing > Auto-apply chromatic adaptation defaults > modern` per applicare automaticamente *White Balance* (camera reference) + *Color Calibration* (CAT16, as shot) a ogni nuovo RAW. Questo evita errori umani e garantisce coerenza tra immagini dello stesso set[^manual].

!!! warning "Input color profile: usare solo matrici standard"
    Il modulo *Color Calibration* presuppone che il modulo *Input Color Profile* utilizzi la **matrice standard** (non custom). Qualsiasi matrice personalizzata viene ignorata durante il calcolo CAT, poiché il CAT si basa su coordinate assolute CIE xyY[^manual]. Usare matrici non standard compromette l’accuratezza dell’adattamento.

## Parametri principali

| Parametro | Descrizione | Range / Default | Note |
|-----------|-------------|-----------------|------|
| **Illuminant** | Tipo di illuminante (same as pipeline (D50), CIE standard illuminant, custom, as shot in camera, più i metodi di rilevamento) | — | L’illuminante predefinito viene inizializzato dai metadati Exif del RAW (`as shot in camera`). In alternativa si può usare il color picker su un colore neutro dell’immagine o, in mancanza, sull’intera immagine[^manual]. |
| **Adaptation** | Modello di adattamento cromatico | `CAT16` (default), `Linear Bradford (1985)`, `Non-linear Bradford (1985)`, `XYZ`, `none (disable)` | `CAT16` è l’opzione predefinita: è più robusta nell’evitare colori immaginari con gamut ampi o ciani e viola saturi, e nella maggior parte dei casi più accurata di Bradford[^manual]. `XYZ` è il metodo meno accurato, sconsigliato salvo test e debug[^manual]. |
| **Temperature** | Temperatura correlata di colore dell'illuminante (CCT) | in kelvin; default `5003 K` (D50), di norma impostata dal rilevamento dell'illuminante | Disponibile **solo** per illuminanti vicini al locus Planckiano (D-daylight o black body). Non appare per `custom` o `invalid CCT`[^manual]. |
| **Hue** | Tinta (LCh space) per illuminante personalizzato | `0°`–`360°`; il valore dipende dall’illuminante corrente (non c’è un default fisso) | Usa con cautela: preferire il color picker o la selezione di aree neutre[^manual]. |
| **Chroma** | Saturazione dell’illuminante personalizzato | `0%`–`100%` (estendibile oltre il range del cursore); il valore dipende dall’illuminante corrente | Cromaticità dell’illuminante personalizzato nello spazio LCh (derivato da CIE Luv)[^manual]. |
| **R / G / B** | Coefficienti del mixer di canali (schede R, G, B) | `-2.000` a `+2.000`; default = matrice identità (1 sul canale omologo, 0 sugli altri) | Su ciascuna scheda i cursori R, G, B scelgono quanto i canali in ingresso influenzano il canale di uscita della scheda: spostando a destra le aree diventano più rosse/verdi/blu (scheda R/G/B), a sinistra più ciano/magenta/gialle. Non modificare se non si intende fare color grading creativo[^manual]. |

## Metodi di rilevamento illuminante

=== "As shot in camera"
    Punto di partenza consigliato. Usa i metadati EXIF della fotocamera (white balance tag, color matrix, ecc.). Richiede che la fotocamera abbia registrato correttamente il WB al momento dello scatto[^manual].

=== "Detect from surfaces"
    Stima l’illuminante dalle superfici dell’immagine, assumendo che il colore medio di una scena naturale sia neutro (ipotesi *gray-world*)[^manual].  
    ✅ Ideale per scene naturali con grigi realistici (pavimenti, muri, pietre).  
    ❌ Fallisce con superfici artificiali dipinte (es. muri gialli, erba sintetica) o immagini fortemente saturate[^manual].

=== "Detect from edges"
    Stima l’illuminante a partire dai bordi dell’immagine, assumendo che i bordi abbiano lo stesso gradiente su tutti i canali. Metodo alternativo a *detect from surfaces* quando mancano superfici neutre.  
    ❌ Come per ogni rilevamento automatico, verificare il risultato (CCT e color patch) prima di fidarsene.

=== "Istanze multiple"
    Per illuminazione mista (finestra + incandescenza): usa istanze separate con maschere non sovrapposte per correggere zone diverse, ciascuna con il proprio illuminante; in questo caso gli avvisi di doppia correzione del modulo possono essere ignorati[^manual].  

## Tab CAT: workflow avanzato

### Il colore dell’illuminante e il CCT

La **color patch** mostra l’illuminante calcolato proiettato nello spazio sRGB. Il suo obiettivo è diventare *bianco puro* dopo l’adattamento. A sinistra della patch è visualizzata la **CCT (Correlated Color Temperature)** approssimata, in Kelvin.

| Etichetta CCT | Significato | Azione consigliata |
|---------------|-------------|---------------------|
| `4248 K (daylight)` | Illuminante molto vicino allo spettro D-daylight (±0.5%) | Usare `D (daylight)` come tipo di illuminante |
| `3200 K (black body)` | Illuminante molto vicino a un corpo nero (±0.5%) | Usare `Planckian (black body)` come tipo di illuminante |
| `5700 K (invalid)` | Illuminante troppo lontano dal locus Planckiano (es. LED, fluorescente, luce al sodio) | Usare `custom` e regolare hue/chroma direttamente in LCh[^manual] |

> **Nota tecnica**: La CCT è solo un’indicazione. Internamente, l’illuminante è sempre rappresentato in coordinate **CIE xyY assolute**, indipendentemente dall’etichetta. Un’etichetta `(invalid)` non implica un errore: significa solo che la temperatura non è fisicamente significativa[^manual].

!!! example "Prova tu: trascina il cursore"
    --8<-- "snippets/sweep-cat-temperature.md"

### Selezione dell’illuminante: cosa cambia

| Opzione | Quando usarla | Effetto sul flusso |
|----------|--------------|---------------------|
| `same as pipeline (D50)` | Per usare *solo* il Channel Mixer senza adattamento | Non esegue adattamento cromatico in questa istanza: resta solo il mixing dei canali nello spazio scelto in *adaptation*[^manual] |
| `CIE standard illuminant` | Se si conosce esattamente la sorgente luminosa (es. lampada da studio 5500K D55) | Illuminanti CIE standard (daylight, incandescent, fluorescent, equi-energy, black body) più un illuminante “LED light” non standard: valori pre-calcolati, affidabili se il sensore è ben profilato[^manual] |
| `custom` | Per correzioni precise o illuminanti non standard | Illuminante scelto con il color picker su un grigio neutro o manualmente con i cursori `hue`/`chroma` in LCh[^manual] |

## Mixer di canali: uso avanzato

Oltre all’adattamento cromatico, **Color Calibration** funziona come un potente *channel mixer*:

- **Grayscale output**: usare la scheda `gray` con `normalize channels` per una conversione monocromatica: i cursori R, G, B scelgono il contributo di ciascun canale (l’immagine viene convertita solo se la somma è diversa da zero)[^manual]  
- **Cross-talk grading**: modificare `R/G/B` nelle schede R, G, B per introdurre interazioni tra canali (sulla scheda G, spostando a sinistra il cursore R le aree rosse virano verso il magenta)[^manual]  
- **Gamut compression**: regolare il cursore `gamut compression` e mantenere attivo `clip negative RGB from gamut` (opzione on/off, da disattivare solo per gestire il gamut mapping manualmente)[^manual]  
- **Black & White**: le schede *brightness* e *colorfulness* regolano luminosità e saturazione in base ai canali R, G, B in ingresso[^manual]

Esempio pratico (da tutorial street photography):
```text
Prima istanza (bilanciamento): 
  illuminant = as shot in camera, adaptation = CAT16

Seconda istanza (B/W conversione):
  tab = gray, normalize channels = ON, cursori R/G/B con somma diversa da zero, opacity = 100%
```

## Consigli operativi

!!! tip "Maschere locali: strategia a doppia istanza"
    Per correggere zone con illuminazione diversa:  
    1. Prima istanza → maschera su zona A (es. cielo) → `detect from edges`  
    2. Seconda istanza → **maschera invertita** su stessa area → `detect from surfaces`  
    Questo evita artefatti di sovrapposizione e garantisce transizioni fluide[^landscape].

!!! warning "Tinta (hue): mai regolarla in isolamento"
    Il cursore `hue` agisce direttamente sul colore dell’illuminante: usarlo solo dopo aver fissato `illuminant`. Meglio usare il color picker su una superficie neutra o creare una maschera su un oggetto grigio noto[^pipeline].

!!! info "Profilo input: linear rec 2020 RGB è obbligatorio per scene-referred"
    I valori predefiniti di *color calibration* presuppongono la matrice standard nel modulo *input color profile*: eventuali impostazioni non standard vengono ignorate, e l’uso di matrici personalizzate è sconsigliato[^manual].

!!! tip "Calibrazione con color checker: workflow ottimale"
    1. Scattare foto del chart sotto illuminazione identica alla scena  
    2. Importare in darktable → attivare `color calibration`  
    3. In fondo al modulo, aprire la sezione `calibrate with a color checker`, scegliere modello e produttore del chart e trascinare gli angoli dell’overlay sui riferimenti del chart  
    4. Premere il pulsante di refresh per calcolare il profilo e controllare il *Profile quality report*  
    5. Salvare il profilo in un preset o stile[^manual]

### Esempio: Correzione multi-illuminante con maschera parametrica
*Da [Some Color calibration ideas](https://www.youtube.com/watch?v=MJJR8DJ3rr8) (05:20–09:40)*  
1. Creare prima istanza di `color calibration` con maschera (parametrica o disegnata) sullo sfondo verde  
2. Impostare `illuminant = custom`, regolare `hue` e `chroma` a occhio, `adaptation = CAT16`  
3. Creare seconda istanza con maschera disegnata sulla coccinella, invertita rispetto alla prima  
4. Nella seconda istanza, impostare `illuminant = detect from edges` (la temperatura viene calcolata dal modulo)  
5. Lasciare attivo `clip negative RGB from gamut` in entrambe le istanze  
6. Ridurre l’`opacity` della seconda istanza se la correzione risulta eccessiva sul rosso[^MJJR8DJ3rr8]

### Esempio: Conversione in bianco e nero con controllo tonale preciso
*Da [Full b&w edits in darktable for street photography](https://www.youtube.com/watch?v=f9szYMJ9wYo) (12:15–15:40)*  
1. Attivare prima istanza di `color calibration` con `tab = gray`, `normalize channels = ON` e cursori R/G/B con somma diversa da zero  
2. Aggiungere seconda istanza con mixing sulle schede R/G/B per accentuare il contrasto nei rossi  
3. Applicare una maschera tonale sulla seconda istanza per limitare l’effetto alle ombre-medie  
4. Regolare `blend mode` e `opacity` a gusto  
5. Verificare con `color assessment mode (Ctrl+B)` che i grigi siano neutri prima di proseguire[^bw-edit]

## Domande frequenti

### Problema: Il modulo non rileva correttamente l’illuminante in interni con LED bianchi freddi  
Con luci LED (in particolare blu) il rilevamento può dare un illuminante con CCT `(invalid)`: l’adattamento funziona comunque, ma conviene passare a `custom` e regolare `hue`/`chroma`. Per le scene con LED blu abilitare anche `gamut compression` e `clip negative RGB from gamut`[^manual].

### Problema: Dopo aver applicato `color calibration`, i verdi appaiono “sbiaditi” o “giallastri”  
Verificare l’illuminante: con un illuminante `custom` impostato male, `hue` e `chroma` spostano il colore dell’intera scena. Meglio correggere a livello di illuminante (color picker su un neutro) che compensare con altri moduli[^MJJR8DJ3rr8].

### Problema: Il color picker non risponde o restituisce valori anomali  
Il color picker per l’illuminante funziona al meglio su un colore neutro (o sull’intera immagine, con l’ipotesi *gray-world*, che non vale per scene artificiali, ad esempio con superfici dipinte)[^manual]. Verificare anche che `input color profile` usi la matrice standard e che `white balance` sia su `camera reference`, perché il modulo assume queste impostazioni[^manual].

## Preset integrati

I preset integrati di `color calibration` sono accessibili dal menu preset del modulo:

| Preset | Quando usarlo | Note |
|---|---|---|
| `basic channel mixer` | Mixer di canali senza adattamento cromatico | Disattiva la CAT e usa solo le schede R/G/B |
| `monochrome \| luminance-based` | Conversione B/N neutra | Scheda *gray* basata sulla luminanza |
| `monochrome \| ILFORD HP5+`, `\| ILFORD DELTA 100`, `\| ILFORD DELTA 400 - 3200`, `\| ILFORD FP4+`, `\| Fuji Acros 100` | Emulazione di pellicole B/N | Pesi R/G/B della scheda *gray* calibrati sulla sensibilità spettrale della pellicola |
| `channel swap \| swap G and B`, `\| swap G and R`, `\| swap R and B` | Infrarosso, effetti creativi | Scambia due canali |

## Riferimenti visuali

![Interfaccia del modulo color calibration (Calibrazione colore) in darktable](../images/ui-color-calibration.png)
*Il modulo «color calibration» (Calibrazione colore) nell'interfaccia di darktable (vista darkroom).*

## Risorse

- [PIXLS.US — Profiling a Camera with Darktable Chart](https://pixls.us/articles/profiling-a-camera-with-darktable-chart/)  
- [darktable User Manual — Color Calibration](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-calibration/)  
- [A Dabble in Photography — Full landscape edit with AI](https://www.youtube.com/watch?v=OERXOFz9lEo)  
- [A Dabble in Photography — Some Color calibration ideas](https://www.youtube.com/watch?v=MJJR8DJ3rr8)  

## Fonti

[^manual]: *darktable User Manual — Color Calibration*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-calibration/) | `processed/darktable-usermanual-en/usermanual-48-en-module-reference-processing-modules-color-calibration.md`
[^pipeline]: *[The darktable pipeline for beginners](https://www.youtube.com/watch?v=1nPW6WPhhTo)* — A Dabble in Photography
[^landscape]: *[Landscape edit with AI](https://www.youtube.com/watch?v=OERXOFz9lEo)* — A Dabble in Photography
[^bw-edit]: *[Full b&w edits in darktable for street photography](https://www.youtube.com/watch?v=f9szYMJ9wYo)* — A Dabble in Photography
[^MJJR8DJ3rr8]: *[Some Color calibration ideas](https://www.youtube.com/watch?v=MJJR8DJ3rr8)* — A Dabble in Photography, timestamp 05:20–09:40 | `processed/video-tutorials/MJJR8DJ3rr8.md`
