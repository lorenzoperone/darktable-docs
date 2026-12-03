# Bilanciamento del bianco (white balance)

Il modulo **white balance** scala i canali RGB dei dati raw per bilanciare i bianchi e aiutare il `demosaic`[^src-temp]. Il suo scopo è *tecnico*: i grigi neutri della scena devono avere valori uguali (R = G = B). Nel flusso *scene-referred* di darktable {{ dt_version }} lavora in tandem con `color calibration`, che calcola poi un bilanciamento percettivamente più accurato dopo l'applicazione del profilo colore d'ingresso[^cc-manual].

!!! info "Fonti e verifica"
    I valori di questa pagina vengono dal manuale utente {{ dt_version }} e dai sorgenti darktable {{ dt_source_tag }} (`temperature.c`). Il confronto con `color calibration` e la divisione dei compiti tra i due moduli sono in [Bilanciamento del bianco: due stadi](../color/white-balance.md).

!!! info "Quando è attivo"
    Per i file raw il modulo è attivo per impostazione predefinita[^src-temp]. Per i raw *monochrome* veri (per esempio quelli di fotocamere monocromatiche) il pulsante di attivazione è nascosto e il modulo mostra «white balance disabled for camera»[^src-temp].

## Panoramica

- Il modulo agisce sui dati raw, prima di `input color profile`: i moduli che lo precedono nella pipeline (`highlights reconstruction`, `raw chromatic aberrations`, `demosaic`, `denoise (profiled)`) ricevono dati già bilanciati[^wb-manual].
- I coefficienti RGB (`red`, `green`, `blue`) sono calcolati automaticamente dalle altre impostazioni e sono nascosti per impostazione predefinita[^wb-manual].
- Il manuale precisa che il modulo `white balance` resta necessario anche quando l'adattamento cromatico è affidato a `color calibration`[^cc-manual].

## Controlli

### Impostazione (`setting`)

Il menu `setting` permette di scegliere un bilanciamento predefinito. Le voci specifiche dipendono dai preset della fotocamera con cui è stata scattata la foto; in aggiunta ne sono previste cinque[^wb-manual]:

| Impostazione | Significato secondo il manuale |
|---|---|
| `as shot` | Il bilanciamento riportato dalla fotocamera |
| `from image area` | Si disegna un rettangolo su un colore neutro dell'immagine e il bilanciamento è calcolato da quell'area |
| `user modified` | L'ultima impostazione modificata a mano; si seleziona automaticamente quando si cambiano temperatura, tinta o coefficienti, e permette di tornare allo stato più recente dopo aver scelto un altro preset |
| `camera reference` | Imposta la temperatura al punto bianco di riferimento della fotocamera, assunto D65 (circa 6502 K); i moltiplicatori sono calcolati in modo che il bianco puro nello spazio colore della fotocamera diventi bianco puro in sRGB D65 |
| `as shot to reference` (predefinito) | Usa il bilanciamento della fotocamera nei moduli precedenti a `input color profile`, per risultati leggermente migliori in `highlights reconstruction`, `raw chromatic aberrations`, `demosaic` e `denoise (profiled)`; la correzione al punto bianco di riferimento avviene più avanti, in `input color profile`, come in `camera reference` |

Gli stessi cinque modi si impostano anche con i pulsanti sopra il menu `setting`[^wb-manual][^src-temp].

Il manuale avverte che, in pochi casi, i coefficienti riportati dalla fotocamera per `as shot` sono errati: per quelle fotocamere può essere preferibile `camera reference`[^wb-manual].

!!! note "Impostazione iniziale"
    Il manuale indica `as shot to reference` come predefinita. Nel sorgente {{ dt_source_tag }} l'impostazione iniziale è `as shot to reference` con il flusso *scene-referred* (o quando un'altra istanza di adattamento cromatico è già presente nella cronologia), `as shot` negli altri casi[^src-temp].

### Finetune

`finetune` ritocca un preset specifico della fotocamera ed è mostrato solo se per quella fotocamera sono disponibili le voci di regolazione fine; la direzione dipende dai preset forniti. Nel sorgente il cursore va da -9 a +9 mired[^wb-manual][^src-temp]. Se la tua fotocamera non ha preset di bilanciamento del bianco, il manuale rimanda alla guida della comunità per proporne di nuovi[^wb-manual].

### Temperature e tint (`scene illuminant temp`)

| Controllo | Cosa fa | Intervallo | Valore di partenza |
|---|---|---|---|
| `temperature` | Temperatura di colore in kelvin | 1901 K – 25000 K | cursore creato a 5000 K |
| `tint` | Dominante dall'asse magenta (valori < 1) al verde (valori > 1) | 0,135 – 2,326 | cursore creato a 1,000 |

Per ogni immagine il valore predefinito effettivo dei due cursori viene ricalcolato dai coefficienti dell'impostazione iniziale; 5000 K e 1,000 sono solo i valori con cui il cursore è creato[^src-temp][^wb-manual].

Un clic sull'etichetta di sezione `scene illuminant temp` fa scorrere tre modalità di colore dei cursori: `no color`, `illuminant color` ed `effect emulation`; `no color` (cursori monocromatici) è il valore predefinito[^wb-manual][^src-temp].

### Coefficienti dei canali (`channel coefficients`)

La sezione `channel coefficients` si espande o si comprime con un clic sull'etichetta o sul triangolo accanto. Contiene i cursori `red`, `green` e `blue`, ciascuno da 0 a 8 con tre decimali[^wb-manual][^src-temp]. Modificare a mano temperatura, tinta o coefficienti seleziona automaticamente `user modified`[^wb-manual].

Per i sensori a quattro canali il sorgente prevede un quarto coefficiente (parametro `various`, etichettato `emerald`), normalmente nascosto; per i sensori CYGM le etichette sono verde, magenta, ciano e giallo[^src-temp].

## Flusso di lavoro

<svg class="pipe" viewBox="0 0 900 126" role="img" aria-label="1. Impostazione iniziale (as shot to reference) → 2. Affinamento (from image area o temperature/tint) → 3. Adattamento cromatico in color calibration"><defs><marker id="pa-whitebalance1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="144.0" y="57.4" text-anchor="middle">1. Impostazione iniziale</text><text class="pipe-m" x="144.0" y="77.4" text-anchor="middle">(as shot to reference)</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">2. Affinamento</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">(from image area</text><text class="pipe-m" x="450.0" y="87.4" text-anchor="middle">o temperature/tint)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="756.0" y="57.4" text-anchor="middle">3. Adattamento cromatico</text><text class="pipe-m" x="756.0" y="77.4" text-anchor="middle">in color calibration</text><path class="pipe-arr" d="M278.0 63.0H314.0" marker-end="url(#pa-whitebalance1)"/><path class="pipe-arr" d="M584.0 63.0H620.0" marker-end="url(#pa-whitebalance1)"/></svg>

1. **Parti dall'impostazione iniziale.** Per un nuovo raw in flusso *scene-referred* è `as shot to reference`, che usa il bilanciamento della fotocamera[^wb-manual][^src-temp].
2. **Se serve, usa `from image area`.** Disegna un rettangolo su un colore *neutro* dell'immagine: il modulo calcola il bilanciamento da quell'area[^wb-manual].
3. **Lascia l'adattamento cromatico a `color calibration`**, se lo usi (vedi sotto)[^cc-manual].

!!! tip "Colore neutro"
    `from image area` calcola il bilanciamento da ciò che gli indichi come neutro. Se l'area scelta ha una dominante propria, il risultato eredita quella dominante: scegli un colore davvero neutro[^wb-manual].

## Relazione con color calibration

`white balance` non è sostituito da `color calibration`: il manuale lo descrive come un passaggio ancora necessario, collegato ai valori di `input color profile`. `white balance` esegue un bilanciamento tecnico («flat») che rende neutri i grigi sotto un illuminante D65 e rende più accurato il `demosaic`, ma non esegue alcun adattamento percettivo alla scena; l'adattamento vero e proprio è eseguito da `color calibration` (scheda **CAT**) sopra le correzioni dei moduli `white balance` e `input color profile`[^cc-manual].

Per applicare automaticamente entrambi i moduli ai nuovi file si imposta `preferences > processing > auto-apply chromatic adaptation defaults` su `modern`; l'opzione `legacy` lascia tutto il bilanciamento a `white balance`[^cc-manual].

I coefficienti RGB di `white balance` devono essere accurati perché `color calibration` si comporti in modo prevedibile[^cc-manual].

!!! warning "Camera reference o as shot to reference?"
    Il manuale dice che, se `color calibration` esegue l'adattamento cromatico e `white balance` non è su `camera reference`, compare un avviso in entrambi i moduli (ignorabile se alcuni sensori richiedono piccole correzioni in `white balance`)[^cc-manual]. Nel sorgente {{ dt_source_tag }} la verifica considera corretta anche la correzione tardiva di `as shot to reference`, l'impostazione iniziale del flusso *scene-referred*[^src-temp-cc]. Per le impostazioni effettivamente applicate al tuo file fanno fede quanto mostrato nei moduli e i loro eventuali avvisi.

## Domande frequenti

### In `color calibration` compare l'avviso «white balance applied twice» (o `white balance module error`)

Significa che `color calibration` esegue l'adattamento cromatico mentre `white balance` applica coefficienti diversi dal riferimento. Il messaggio propone di impostare `white balance` su camera reference (D65) oppure di disattivare l'adattamento cromatico in `color calibration`[^src-temp-cc][^cc-manual].

### Il modulo mostra «white balance disabled for camera»

Succede per i file raw monocromatici veri: il pulsante di attivazione è nascosto e il modulo non viene applicato[^src-temp].

### Non trovo i coefficienti RGB

Sono nascosti per impostazione predefinita: espandi la sezione `channel coefficients`[^wb-manual].

## Scheda sintetica: intervalli e predefiniti verificati

Valori dai sorgenti darktable {{ dt_source_tag }} e dal manuale.

| Controllo | Intervallo | Predefinito |
|---|---|---|
| `red`, `green`, `blue` | 0 – 8 (tre decimali) | calcolati dall'impostazione scelta[^src-temp][^wb-manual] |
| `temperature` | 1901 K – 25000 K | per immagine; cursore creato a 5000 K[^src-temp] |
| `tint` | 0,135 – 2,326 (tre decimali) | per immagine; cursore creato a 1,000[^src-temp] |
| `finetune` | da -9 a +9 mired | 0[^src-temp] |
| `setting` | `as shot`, `from image area`, `user modified`, `camera reference`, `as shot to reference` più i preset della fotocamera | `as shot to reference` (flusso *scene-referred*) o `as shot`[^src-temp][^wb-manual] |

## Cosa non è verificato in questa pagina

Non sono riportati valori tipici di temperatura, tinta o coefficienti per specifiche condizioni di luce o fotocamere, né numeri tratti da video: non sono documentati nel manuale né ricavabili dal sorgente. Gli elenchi di preset per fotocamera dipendono dai dati di preset di darktable e non sono qui riprodotti. Non è verificato l'effetto esatto delle modalità `illuminant color` ed `effect emulation` dei cursori.

## Riferimenti visuali

![Interfaccia del modulo white balance (Bilanciamento del bianco) in darktable](../images/ui-white-balance.png)
*Il modulo «white balance» (Bilanciamento del bianco) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- [darktable user manual — white balance](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/white-balance/)
- [darktable user manual — color calibration](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-calibration/)
- [Bilanciamento del bianco: due stadi](../color/white-balance.md)

## Fonti

[^wb-manual]: darktable user manual - white balance, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/white-balance/
[^cc-manual]: darktable user manual - color calibration, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-calibration/
[^src-temp]: Sorgente darktable `release-5.6.2`, `src/iop/temperature.c`, https://github.com/darktable-org/darktable/blob/release-5.6.2/src/iop/temperature.c
[^src-temp-cc]: Sorgente darktable `release-5.6.2`, `src/iop/channelmixerrgb.c`, https://github.com/darktable-org/darktable/blob/release-5.6.2/src/iop/channelmixerrgb.c
