# Calibrazione colore (color calibration)

Il modulo **color calibration** è un modulo completo per correzioni dello spazio colore: adattamento cromatico, bilanciamento del bianco, mixer di canali e conversione in monocromatico con emulazione della pellicola. L'adattamento cromatico usa per impostazione predefinita il modello **CAT16** (Chromatic Adaptation Transform). Lavora in coppia con il modulo `white balance` (non lo sostituisce): `white balance` esegue una correzione tecnica iniziale, mentre `color calibration` calcola un bilanciamento percettivamente più accurato dopo l'applicazione del profilo colore d'ingresso[^manual].

!!! info "Fonti e verifica"
    Questa pagina segue il manuale utente {{ dt_version }} e i sorgenti darktable {{ dt_source_tag }} (`channelmixerrgb.c`). Il confronto con `white balance` è anche in [Bilanciamento del bianco: due stadi](../color/white-balance.md).

!!! note "Informazioni tecniche"
    Secondo il manuale, ingresso e uscita sono lineari, RGB, *scene-referred*; l'elaborazione interna è lineare in RGB o XYZ. Il modulo è correttivo o creativo[^manual]. Nel sorgente appartiene al gruppo colore e supporta i metodi di fusione (maschere)[^src-cc].

## Approccio a due stadi

| Stadio | Modulo | Funzione |
|--------|--------|----------|
| 1 | `white balance` | Bilanciamento tecnico «piatto»: i grigi sotto un illuminante D65 risultano acromatici e il `demosaic` è più accurato; il manuale lo descrive in modalità `camera reference`[^manual] |
| 2 | `color calibration` (scheda **CAT**) | Adattamento cromatico basato sull'illuminante della scena, eseguito sopra le correzioni di `white balance` e `input color profile`[^manual] |

> *[…] the white balance module makes some initial adjustments (required for the demosaic module to work effectively), and the color calibration module then calculates a more perceptually-accurate white balance after the input color profile has been applied.*[^manual]

`white balance` opera *prima* del profilo colore d'ingresso; `color calibration` agisce *dopo* e calcola un adattamento coerente con l'illuminante, non una semplice correzione RGB fissa. Perché il modulo funzioni in modo prevedibile, i coefficienti RGB di `white balance` devono essere accurati; alcuni sensori possono richiedere piccole correzioni in quel modulo, e in tal caso gli avvisi di `color calibration` possono essere ignorati[^manual].

!!! tip "Flusso moderno"
    Con `preferences > processing > auto-apply chromatic adaptation defaults` su `modern`, darktable applica automaticamente `white balance` e `color calibration` ai nuovi file; con `legacy` tutto il bilanciamento resta in `white balance`. Altri moduli, come `color balance rgb`, restano disponibili per la grading creativa a valle[^manual].

!!! warning "Camera reference o as shot to reference?"
    Il manuale cita `camera reference` come impostazione di `white balance` attesa da `color calibration`. Nel sorgente {{ dt_source_tag }} l'impostazione iniziale con il flusso *scene-referred* è `as shot to reference`, e la verifica degli avvisi di `color calibration` la considera corretta quanto `camera reference`[^src-temp][^src-cc]. Per le impostazioni effettivamente applicate al tuo file fanno fede quanto mostrato nei moduli e i loro avvisi.

!!! warning "Input color profile: usare solo matrici standard"
    I valori predefiniti di `color calibration` presuppongono la **matrice standard** in `input color profile`: qualsiasi impostazione non standard viene ignorata e l'uso di matrici personalizzate è sconsigliato[^manual].

## Controlli principali

Il modulo ha le schede **CAT**, **R**, **G**, **B**, **colorfulness**, **brightness** e **gray**, più le sezioni in fondo `area color mapping` e `calibrate with a color checker`[^src-cc][^manual].

| Controllo | Descrizione | Intervallo / predefinito | Note |
|-----------|-------------|--------------------------|------|
| `adaptation` | Spazio colore di lavoro in cui il modulo esegue la trasformazione di adattamento e il mixing | `CAT16` (predefinito), `Linear Bradford (1985)`, `Non-linear Bradford (1985)`, `XYZ`, `none (disable)` | `CAT16` è più robusto nell'evitare colori immaginari con gamut ampi o ciani e viola saturi, e nella maggior parte dei casi più accurato di Bradford. `Linear Bradford` è accurato per illuminanti vicini alla luce diurna ma può produrre colori fuori gamut con illuminanti difficili. `XYZ` è il meno accurato, sconsigliato salvo test e debug[^manual]. |
| `illuminant` | Tipo di illuminante supposto per la scena | `same as pipeline (D50)`, `CIE standard illuminant`, `custom`, `as shot in camera` | L'illuminante iniziale è letto dai metadati Exif del RAW (`as shot in camera`)[^manual]. Nella struttura dei parametri del sorgente il valore predefinito è `D (daylight)`[^src-cc]. |
| `temperature` | Temperatura dell'illuminante, per regolare con precisione lungo il locus Planckiano | cursore 3000 K – 7000 K, limiti 1667 K – 25000 K; predefinito 5003 K nella struttura dei parametri | Compare solo per illuminanti vicini al locus Planckiano; non compare per `custom`[^manual][^src-cc]. |
| `hue` | Tinta dell'illuminante personalizzato, in LCh (derivato da CIE Luv) | 0° – 360° | Compare con l'illuminante `custom`[^manual][^src-cc]. |
| `chroma` | Croma dell'illuminante personalizzato, in LCh (derivato da CIE Luv) | cursore 0 % – 100 %, limite 300 % | Compare con l'illuminante `custom`[^manual][^src-cc]. |
| `gamut compression` | Comprime la croma preservando la luminanza e, per quanto possibile, la tinta, per riportare l'immagine nel gamut dello spazio di lavoro | cursore 0 – 4, limite 12; predefinito 1,0 | Utile per le scene con luci LED blu[^manual][^src-cc]. |
| `clip negative RGB from gamut` | Azzera i valori RGB negativi | attivo per impostazione predefinita | Distruttivo per il colore (può cambiare la tinta) ma garantisce un'uscita valida; da disattivare solo per gestire il gamut mapping manualmente[^manual][^src-cc]. |
| `input R / G / B` (schede R, G, B) | Quanto i canali in ingresso influenzano il canale di uscita della scheda | da -2,000 a +2,000, tre decimali; predefinito = matrice identità | Spostando a destra le aree diventano più rosse/verdi/blu (scheda R/G/B), a sinistra più ciano/magenta/gialle[^manual][^src-cc]. |

Se l'illuminante è `custom`, compaiono `hue` e `chroma`; con le altre modalità il modulo mostra i controlli pertinenti (per esempio `temperature` o le sorgenti fluorescenti e LED dei CIE standard)[^manual][^src-cc].

## Come impostare l'illuminante

=== "As shot in camera"
    Punto di partenza predefinito: l'illuminante è calcolato dai metadati Exif del RAW (bilanciamento del bianco impostato in macchina). Per ripristinare questo comportamento seleziona `as shot in camera`[^manual].

=== "Color picker"
    Il selettore a destra del campione colore permette di scegliere un colore neutro dell'immagine o, in mancanza, l'intera immagine: l'algoritmo usa la media dell'area come illuminante. Il metodo si basa sull'ipotesi *gray-world* (il colore medio di una scena naturale è neutro) e non funziona per scene artificiali, per esempio con superfici dipinte[^manual].

=== "CIE standard illuminant"
    Illuminanti CIE standard (luce diurna, incandescente, fluorescente, equi-energia, corpo nero) più un illuminante «LED light» non standard: valori precalcolati, utilizzabili direttamente se il sensore è ben profilato[^manual].

=== "Custom"
    Illuminante scelto con il color picker su un grigio neutro oppure impostato a mano con `hue` e `chroma`[^manual].

=== "Istanze multiple"
    Per illuminazione mista usa istanze separate con maschere non sovrapposte, ciascuna con il proprio illuminante; in questo caso gli avvisi di doppia correzione possono essere ignorati[^manual].

!!! note "Rilevamento automatico non disponibile"
    Il manuale {{ dt_version }} non documenta metodi di rilevamento automatico dell'illuminante. Nel sorgente {{ dt_source_tag }} il codice di rilevamento automatico («AI», con le voci `detect from surfaces` e `detect from edges`) è disattivato in compilazione, con il commento che la funzione «non è abbastanza buona»[^src-cc]. Per questo la pagina non lo descrive.

## Scheda CAT: il colore dell'illuminante e il CCT

La **color patch** mostra il colore dell'illuminante calcolato, proiettato in sRGB. Lo scopo dell'adattamento è trasformare questo colore in bianco puro. A sinistra della patch compare la **CCT** (correlated color temperature) approssimata, in kelvin[^manual].

| Etichetta dopo la CCT | Significato | Azione consigliata dal manuale |
|---|---|---|
| `(daylight)` | Illuminante vicino a uno spettro di luce diurna ideale (±0,5 %): la CCT è significativa | Usare l'illuminante `D (daylight)` |
| `(black body)` | Illuminante vicino a uno spettro di corpo nero (planckiano) entro ±0,5 %: la CCT è significativa | Usare l'illuminante `Planckian (black body)` |
| `(invalid)` | Illuminante troppo lontano da entrambi gli spettri: la CCT non ha significato | Usare l'illuminante `custom` |

> **Nota tecnica**: internamente l'illuminante è sempre rappresentato in coordinate **CIE xyY assolute**. Un'etichetta `(invalid)` non indica un errore: l'adattamento funziona comunque, il tag dice solo che il colore dell'illuminante non è legato con precisione alla CCT mostrata[^manual].

Passando da un illuminante a un altro il modulo cerca di tradurre le impostazioni precedenti; il passaggio a `custom` conserva le impostazioni, gli altri passaggi possono introdurre piccoli errori di arrotondamento[^manual].

!!! example "Prova tu: trascina il cursore"
    --8<-- "snippets/sweep-cat-temperature.md"

### Selezione dell'illuminante: cosa cambia

| Opzione | Quando usarla | Effetto sul flusso |
|----------|--------------|---------------------|
| `same as pipeline (D50)` | Per usare solo il mixer di canali, senza adattamento | Non esegue adattamento cromatico in questa istanza: resta solo il mixing dei canali nello spazio scelto in `adaptation`[^manual] |
| `CIE standard illuminant` | Se si conosce esattamente la sorgente luminosa | Valori precalcolati, affidabili se il sensore è ben profilato[^manual] |
| `custom` | Per illuminanti non standard o correzioni precise | Illuminante scelto con il color picker su un grigio neutro o manualmente con `hue` e `chroma` in LCh[^manual] |

## Avvisi del modulo

`color calibration` mostra avvisi quando le ipotesi del flusso di adattamento cromatico sono violate[^manual]:

- se `color calibration` esegue l'adattamento ma `white balance` non è su `camera reference`, l'avviso compare in entrambi i moduli: si risolve impostando `camera reference` oppure disattivando l'adattamento in `color calibration` (alcuni sensori richiedono piccole correzioni in `white balance`: in quel caso l'avviso si può ignorare);
- se due o più istanze eseguono l'adattamento, l'errore compare sulla seconda; con maschere non sovrapposte l'avviso si può ignorare. Per impostazione predefinita una nuova istanza creata mentre un'altra esegue già l'adattamento ha `adaptation` su `none (bypass)`.

L'adattamento si disattiva impostando `adaptation` su `none` o `illuminant` su `same as pipeline (D50)`. Gli utenti avanzati possono nascondere gli avvisi con `preferences > processing > show warning messages`; con preset personalizzati, scansioni di pellicola o JPEG gli avvisi possono e devono essere ignorati[^manual].

## Mixer di canali

Oltre all'adattamento cromatico, `color calibration` è un mixer di canali: il resto del modulo regola i canali di uscita R, G, B, colorfulness, brightness e gray in funzione delle intensità relative dei canali R, G, B in ingresso[^manual]. Il mixing avviene nello spazio scelto in `adaptation`; con `none` avviene nello spazio RGB di lavoro della pipeline[^manual].

- **Cross-talk grading**: modificando i cursori nelle schede R, G, B i canali si influenzano a vicenda; sulla scheda G, spostando a sinistra il cursore `input R` le aree rosse virano verso il magenta[^manual].
- **Colorfulness e brightness**: le schede `colorfulness` e `brightness` regolano saturazione e luminosità in base ai canali R, G, B in ingresso, preservando i rapporti RGB per mantenere la tinta; `normalize channels` cerca di mantenere costante saturazione o luminosità complessiva[^manual].
- **Gray**: la scheda `gray` produce un'uscita monocromatica; l'immagine è convertita solo se la somma dei tre cursori è diversa da zero. Più peso al canale R tende a ammorbidire gli incarnati, più peso al B fa emergere più dettaglio[^manual].
- **Saturation algorithm**: un menu permette di passare al nuovo algoritmo di saturazione 2021 per le modifiche create con versioni più vecchie; non compare per le modifiche che già usano l'ultima versione[^manual].

Per gli incarnati il manuale porta come esempi pesi `[0,9; 0,3; -0,3]` (incarnati più morbidi) e `[0,4; 0,75; -0,15]` (più dettaglio) nella scheda `gray`; in entrambi il canale B è ridotto per non enfatizzare la grana della pelle[^manual].

## Area color mapping

La sezione `area color mapping` serve per l'editing in serie: si definisce una cromaticità di destinazione (tinta e croma) per un'area di controllo e la si confronta con la stessa area in altre immagini[^manual].

1. **Imposta il target**: inserisci a mano i valori L, h, c, oppure con `area mode` su `measure` attiva il selettore e disegna un rettangolo sull'area di controllo.
2. **Applica il target**: aprendo una nuova immagine `area mode` torna su `correction`; con il selettore si riseleziona l'area di controllo e il modulo calcola l'illuminante necessario.
3. **Disattiva la mappatura**: i valori restano attivi, anche dopo il riavvio, finché non si riportano `lightness` a 50 e `chroma` a 0; l'intestazione mostra «area color mapping (active)» quando la mappatura è attiva.

L'opzione `take channel mixing into account` determina se il target è misurato dopo la sola CAT o anche dopo il mixer di canali; il manuale la raccomanda nella maggior parte dei casi e chiede di usare la stessa impostazione in misura e applicazione[^manual].

## Calibrazione con color checker

Il mixer di canali può migliorare l'accuratezza del profilo colore d'ingresso calcolando impostazioni ad hoc da una foto di un color checker; il risultato è salvato come impostazioni del modulo, in un preset o in uno stile[^manual]. Il manuale supporta i target X-Rite ColorChecker 24 (prima e dopo il 2014), Datacolor SpyderCheckr 24 (prima e dopo il 2018), SpyderCheckr 48 (prima e dopo il 2018) e SpyderCheckr Photo; i target personalizzati non sono ammessi[^manual].

1. Abilita `lens correction` per correggere eventuali vignettature che falserebbero la calibrazione.
2. In fondo al modulo apri la sezione `calibrate with a color checker`.
3. Scegli modello e produttore del chart e trascina gli angoli dell'overlay sui riferimenti del chart.
4. Premi il pulsante di refresh per calcolare il profilo e controlla il *profile quality report*; se è buono puoi usare la validazione, altrimenti cambia la strategia di `optimize for` e ripeti.
5. Salva il profilo in un preset o stile, oppure copia e incolla le impostazioni sulle immagini scattate nelle stesse condizioni[^manual].

Il profilo è valido solo per la combinazione di spazio CAT, `white balance` e `input color profile` usata; per uno stile generico vanno incluse anche le impostazioni di quei moduli[^manual].

## Consigli operativi

!!! tip "Maschere locali: due istanze"
    Per correggere zone con illuminazione diversa crea un'istanza per le correzioni globali con una maschera che esclude le parti da trattare diversamente, poi una seconda istanza con la maschera della prima aggiunta come *raster mask* e invertita[^manual].

!!! warning "Hue e chroma servono solo per `custom`"
    I cursori `hue` e `chroma` impostano direttamente il colore dell'illuminante e compaiono con l'illuminante `custom`. Per un'impostazione precisa il manuale suggerisce il color picker su un grigio neutro[^manual].

## Domande frequenti

### Il CCT è etichettato `(invalid)`: è un errore?

No: significa che l'illuminante non è vicino né a uno spettro diurno né a un corpo nero, quindi la CCT è priva di significato. Passa a `custom` e regola `hue` e `chroma`; l'adattamento funziona comunque[^manual].

### La scena ha luci LED blu e compaiono artefatti ai bordi del gamut

Il manuale indica `gamut compression` come strumento utile per le scene con LED blu, e raccomanda di non disattivare `clip negative RGB from gamut` salvo gestione manuale del gamut[^manual].

### Il color picker dà risultati anomali

Il color picker per l'illuminante funziona al meglio su un colore neutro (o sull'intera immagine, con l'ipotesi *gray-world*, che non vale per scene artificiali). Verifica anche che `input color profile` usi la matrice standard e che `white balance` sia nello stato atteso (vedi l'avviso sopra)[^manual].

## Preset integrati

Dal menu preset del modulo[^src-cc]:

| Preset | Note |
|---|---|
| `scene-referred default` | Compare con il flusso *scene-referred* e viene applicato automaticamente[^src-cc] |
| `basic channel mixer` | Mixer di canali senza adattamento: `adaptation` su `none` e `illuminant` su `same as pipeline` |
| `monochrome \| luminance-based` | Conversione in bianco e nero basata sulla luminanza, senza la discrepanza di punto bianco di `color balance rgb` con croma globale a -100 %[^manual] |
| `monochrome \| ILFORD HP5+`, `\| ILFORD DELTA 100`, `\| ILFORD DELTA 400 - 3200`, `\| ILFORD FP4+`, `\| Fuji Acros 100` | Emulazioni di pellicole in bianco e nero, costruite secondo il sorgente a partire dalle sensibilità spettrali fornite dai produttori |
| `channel swap \| swap G and B`, `\| swap G and R`, `\| swap R and B` | Scambia due canali |

## Scheda sintetica: intervalli e predefiniti verificati

Valori dai sorgenti darktable {{ dt_source_tag }}[^src-cc].

| Controllo | Intervallo | Predefinito |
|---|---|---|
| `adaptation` | CAT16, Linear Bradford, Non-linear Bradford, XYZ, none | CAT16 |
| `temperature` | 1667 K – 25000 K (cursore 3000 K – 7000 K) | 5003 K |
| `hue` | 0° – 360° | dipende dall'illuminante |
| `chroma` | 0 % – 300 % (cursore 0 % – 100 %) | dipende dall'illuminante |
| `gamut compression` | 0 – 12 (cursore 0 – 4) | 1,0 |
| `clip negative RGB from gamut` | attivo / non attivo | attivo |
| `input R/G/B` (schede R, G, B, colorfulness, brightness, gray) | da -2,000 a +2,000 | identità per R, G, B |

## Cosa non è verificato in questa pagina

Non sono riportati valori tipici di `hue`/`chroma` per sorgenti di luce specifiche, risultati numerici di rilevamento automatico, né procedure tratte da video. L'etichetta italiana del menu `adaptation` per la voce senza adattamento è riportata dal manuale in due forme (`none (disable)` e `none (bypass)`). Il comportamento effettivo dei preset film oltre a quanto indicato nel sorgente non è verificato.

## Riferimenti visuali

![Interfaccia del modulo color calibration (Calibrazione colore) in darktable](../images/ui-color-calibration.png)
*Il modulo «color calibration» (Calibrazione colore) nell'interfaccia di darktable (vista darkroom).*

## Risorse

- [darktable User Manual — color calibration](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-calibration/)
- [Bilanciamento del bianco: due stadi](../color/white-balance.md)
- [PIXLS.US — Profiling a Camera with Darktable Chart](https://pixls.us/articles/profiling-a-camera-with-darktable-chart/)

## Fonti

[^manual]: *darktable User Manual — color calibration*, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-calibration/
[^src-cc]: Sorgente darktable `release-5.6.2`, `src/iop/channelmixerrgb.c`, https://github.com/darktable-org/darktable/blob/release-5.6.2/src/iop/channelmixerrgb.c
[^src-temp]: Sorgente darktable `release-5.6.2`, `src/iop/temperature.c`, https://github.com/darktable-org/darktable/blob/release-5.6.2/src/iop/temperature.c
