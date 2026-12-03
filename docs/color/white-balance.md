# Bilanciamento del bianco

In darktable {{ dt_version }} il bilanciamento del bianco nel flusso *scene-referred* è diviso tra due moduli che lavorano in tandem: `white balance` esegue una correzione tecnica iniziale, `color calibration` calcola poi un adattamento cromatico percettivo[^cc-manual]. Questa pagina spiega come si dividono i compiti; i controlli di ciascun modulo sono descritti nelle pagine dedicate: [white balance](../modules/white-balance.md) e [color calibration](../modules/color-calibration.md).

## Bilanciamento del bianco e adattamento cromatico

Il manuale distingue due obiettivi[^cc-manual]:

- il **bilanciamento del bianco** vuole solo garantire che bianchi e grigi siano davvero neutri (R = G = B) e «non si preoccupa del resto della gamma di colori»: è quindi un adattamento cromatico solo parziale;
- l'**adattamento cromatico** (*chromatic adaptation*) cerca di prevedere come apparirebbero tutte le superfici della scena se fossero illuminate dallo stesso illuminante del monitor.

Per questo il flusso moderno usa entrambi i moduli[^cc-manual]:

1. `white balance` esegue una correzione tecnica di base, necessaria perché `demosaic` lavori in modo efficace e collegata ai valori di `input color profile`;
2. `color calibration` (scheda **CAT**) esegue l'adattamento cromatico vero e proprio, dopo l'applicazione del profilo colore d'ingresso.

## Stadio 1: white balance (tecnico)

Il modulo `white balance` imposta i coefficienti dei canali RGB. Il manuale elenca queste impostazioni (`setting`)[^wb-manual]:

| Impostazione | Significato secondo il manuale |
|---|---|
| `as shot` | Bilanciamento riportato dalla fotocamera |
| `from image area` | Si disegna un rettangolo su un colore neutro dell'immagine e il bilanciamento è calcolato da quell'area |
| `user modified` | L'ultima impostazione modificata a mano; si seleziona automaticamente quando si cambiano temperatura, tinta o coefficienti |
| `camera reference` | Imposta la temperatura al punto bianco di riferimento della fotocamera, assunto D65 (circa 6502 K); i moltiplicatori sono calcolati in modo che il bianco puro nello spazio colore della fotocamera diventi bianco puro in sRGB D65 |
| `as shot to reference` (predefinito) | Usa il bilanciamento della fotocamera nei moduli precedenti a `input color profile` (per risultati leggermente migliori in `highlights reconstruction`, `raw chromatic aberrations`, `demosaic`, `denoise (profiled)`); la correzione al punto bianco di riferimento avviene più avanti in `input color profile`, come in `camera reference` |

Il manuale avverte che in pochi casi i coefficienti riportati dalla fotocamera per `as shot` sono errati: per quelle fotocamere può essere preferibile `camera reference`[^wb-manual].

Il sorgente conferma che, con il flusso *scene-referred*, l'impostazione iniziale del modulo è `as shot to reference`; nel flusso *display-referred* è `as shot`[^src-temp].

!!! note "Dove si fa il resto"
    Il manuale indica `color calibration` come il modo moderno di gestire bilanciamento del bianco e adattamento cromatico nei flussi *scene-referred*, e `color balance rgb` per la grading creativa a valle[^cc-manual][^prefs-manual].

## Stadio 2: color calibration (adattamento cromatico)

Nella scheda **CAT** di `color calibration` si imposta l'illuminante che si suppone abbia illuminato la scena; l'algoritmo trasforma quel colore in bianco puro[^cc-manual].

Per impostazione predefinita il modulo[^cc-manual]:

- legge dai dati Exif del RAW il bilanciamento del bianco impostato in macchina;
- lo corregge con il riferimento di `white balance` (camera reference);
- lo corregge ulteriormente con il profilo d'ingresso in uso (solo matrice standard).

Per coerenza, i valori predefiniti di `color calibration` assumono sempre la matrice standard in `input color profile`; l'uso di matrici personalizzate è quindi sconsigliato. I coefficienti RGB di `white balance` devono inoltre essere accurati perché il modulo si comporti in modo prevedibile[^cc-manual].

Se `white balance` non è su `camera reference` mentre `color calibration` esegue l'adattamento, il manuale prevede un avviso in entrambi i moduli; alcuni sensori possono però richiedere piccole correzioni in `white balance`, e in quel caso l'avviso può essere ignorato[^cc-manual].

### Controlli della scheda CAT

| Controllo | Cosa fa, secondo il manuale |
|---|---|
| `adaptation` | Spazio in cui si esegue la trasformazione di adattamento: `Linear Bradford (1985)`, `CAT16 (2016)` (predefinito, più robusto contro i colori immaginari), `Non-linear Bradford (1985)`, `XYZ` (meno accurato, sconsigliato salvo test), `none (disable)` |
| `illuminant` | Tipo di illuminante supposto: `same as pipeline (D50)` (nessun adattamento, solo channel mixing), `CIE standard illuminant`, `custom`, `as shot in camera` |
| `temperature` | Regola la temperatura dell'illuminante; compare solo per illuminanti vicini al locus planckiano. Spostando a destra si assume un illuminante più blu e l'immagine compensata appare più calda |
| `hue`, `chroma` | Con l'illuminante `custom`: tinta e croma dell'illuminante in LCh (derivato da CIE Luv) |
| `gamut compression` | Comprime la croma preservando luminanza e, per quanto possibile, tinta, per riportare l'immagine nella gamma dello spazio di lavoro; utile per le luci LED blu |
| `clip negative RGB from gamut` | Azzera i valori RGB negativi; distruttivo per il colore, ma garantisce un'uscita valida |

Fonte: manuale[^cc-manual]. Il selettore (*picker*) accanto al campione colore permette di rilevare l'illuminante dall'immagine: scegliendo un colore neutro o l'intera immagine, l'algoritmo usa la media dell'area come illuminante, secondo l'ipotesi *gray-world*, che non vale per scene artificiali (per esempio con superfici dipinte)[^cc-manual].

### Il valore CCT e i tag

Accanto al campione colore compare la temperatura di colore correlata (CCT). Il manuale spiega i tre tag[^cc-manual]:

- `(daylight)`: l'illuminante è vicino a uno spettro di luce diurna ideale (±0,5 %); il valore è significativo e conviene l'illuminante «D (daylight)»;
- `(black body)`: vicino a uno spettro di corpo nero (planckiano) entro ±0,5 %; conviene l'illuminante «Planckian (black body)»;
- `(invalid)`: il valore è privo di significato perché lo spettro è lontano da entrambi; conviene l'illuminante `custom`. L'adattamento funziona comunque, il tag indica solo che il colore dell'illuminante non è legato con precisione alla CCT mostrata.

Il colore dell'illuminante mostrato nel campione viene sempre rispettato dall'algoritmo.

## Illuminazione mista

A differenza di `white balance`, `color calibration` può usare le maschere. Il manuale propone questa procedura[^cc-manual]:

1. creare un'istanza di `color calibration` per le correzioni globali, con una maschera che esclude le parti da trattare diversamente;
2. creare una seconda istanza, aggiungere la maschera della prima come *raster mask* e invertirla.

Se due o più istanze tentano l'adattamento cromatico, il modulo mostra un avviso sulla seconda; nel caso delle maschere l'avviso può essere ignorato. Per impostazione predefinita, ogni nuova istanza creata mentre un'altra esegue già l'adattamento ha `adaptation` su `none (bypass)` per evitare la doppia correzione[^cc-manual].

## Come attivare il flusso moderno

L'opzione `preferences > processing > auto-apply chromatic adaptation defaults` accetta `modern` o `legacy`. Con `modern` darktable applica automaticamente `white balance` e `color calibration` ai nuovi file; con `legacy` il bilanciamento resta interamente in `white balance`. In entrambi i casi si possono usare altri moduli, come `color balance rgb`, per la grading creativa a valle[^cc-manual].

L'opzione `auto-apply pixel workflow defaults` su `scene-referred (filmic)` abilita automaticamente `filmic rgb`, `exposure` e `color calibration` per le nuove modifiche. Il manuale precisa che, usando `color calibration`, il modulo `white balance` deve essere attivo e impostato su `camera reference`[^prefs-manual].

!!! warning "Nota di coerenza con il sorgente"
    Il manuale cita `camera reference` come impostazione richiesta, ma nel sorgente {{ dt_version }} l'impostazione iniziale con il flusso *scene-referred* è `as shot to reference`[^src-temp]. Per le impostazioni effettivamente applicate al proprio file, fa fede quanto mostrato nel modulo e gli eventuali avvisi.

## Pagine di riferimento in questa guida

- [white balance](../modules/white-balance.md): controlli e preset del modulo.
- [color calibration](../modules/color-calibration.md): CAT, channel mixing, color checker.
- [Scene-referred](scene-referred.md): il flusso in cui i due moduli si inseriscono.

## Scheda sintetica: intervalli e predefiniti verificati

Valori ricavati dai sorgenti darktable `release-5.6.2` e dal manuale.

| Modulo | Controllo | Intervallo / valore | Predefinito |
|---|---|---|---|
| `white balance` | `red`, `green`, `blue` (coefficienti) | 0 – 8 | calcolati dall'impostazione scelta[^src-temp][^wb-manual] |
| `white balance` | `temperature` (cursore) | 1901 K – 25000 K | 5000 K (valore iniziale del cursore)[^src-temp] |
| `white balance` | `tint` (cursore) | 0,135 – 2,326 | 1,000[^src-temp] |
| `white balance` | `finetune` | da -9 a +9 mired | 0[^src-temp] |
| `white balance` | `setting` iniziale | `as shot to reference` (*scene-referred*), `as shot` (*display-referred*) | n/d[^src-temp] |
| `color calibration` | `adaptation` | CAT16, Bradford lineare e non lineare, XYZ, nessuna | CAT16[^src-cc] |
| `color calibration` | `temperature` | 1667 K – 25000 K (cursore: 3000 K – 7000 K) | 5003 K[^src-cc] |
| `color calibration` | `hue` (illuminante custom) | 0° – 360° | determinato dall'illuminante[^src-cc] |
| `color calibration` | `chroma` (illuminante custom) | 0 % – 300 % (limite massimo del cursore) | determinato dall'illuminante[^src-cc] |
| `color calibration` | `gamut compression` | 0 – 12 (cursore fino a 4) | 1,0[^src-cc] |
| `color calibration` | `clip negative RGB from gamut` | attivo / non attivo | attivo[^src-cc] |

Il predefinito di `illuminant` nella struttura del sorgente è `D (daylight)`, con `x`, `y` e temperatura 5003 K; il comportamento effettivo dei nuovi file in darktable, però, parte da `as shot in camera` (valori letti dall'Exif) quando si usa il flusso moderno[^src-cc][^cc-manual].

## Cosa non è verificato in questa pagina

Non sono riportati valori tipici di tinta/croma per sorgenti di luce specifiche, risultati numerici di rilevamento automatico dell'illuminante, intervalli «consigliati» per le impostazioni, né esempi con numeri tratti da video: non sono documentati nel manuale né ricavabili dal sorgente.

## Fonti

[^cc-manual]: *darktable user manual -- color calibration*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-calibration/)
[^wb-manual]: *darktable user manual -- white balance*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/white-balance/)
[^prefs-manual]: *darktable user manual -- preferences & settings, processing*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/preferences-settings/processing/)
[^src-temp]: Sorgente darktable `release-5.6.2`, `src/iop/temperature.c`, [GitHub](https://github.com/darktable-org/darktable/blob/release-5.6.2/src/iop/temperature.c)
[^src-cc]: Sorgente darktable `release-5.6.2`, `src/iop/channelmixerrgb.c`, [GitHub](https://github.com/darktable-org/darktable/blob/release-5.6.2/src/iop/channelmixerrgb.c)
