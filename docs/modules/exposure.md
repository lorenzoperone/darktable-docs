# Esposizione (exposure)

Il modulo **exposure** aumenta o diminuisce la luminosità globale dell'immagine. Il manuale lo descrive come un modo per «rifare l'esposizione dello scatto come se si fosse ancora in macchina», con uno schiarimento che non altera i colori, simile all'aumento della sensibilità ISO[^manual]. Lavora in RGB lineare, *scene-referred*: ingresso, elaborazione e uscita sono tutti lineari[^manual].

Per impostazione predefinita sta nella parte *scene-referred*, lineare, camera RGB della pipeline, **prima** dell'applicazione del profilo colore di input[^manual]. Nel flusso di base di {{ dt_version }} è il punto in cui si fissa la luminosità dei toni medi, prima che il tone mapper (`filmic rgb`, `sigmoid`, `agx`) comprima la gamma dinamica.

## Modalità

Il modulo ha due modalità di funzionamento[^manual]:

- **manual**: imposti a mano esposizione e correzione del livello del nero;
- **automatic** (solo immagini RAW): darktable analizza l'istogramma e sceglie la compensazione di esposizione che porta il *percentile* selezionato al *target level* selezionato. È utile per applicare la stessa esposizione a molte immagini; il manuale cita come caso tipico il deflickering dei time-lapse.

## Parametri

I valori che seguono sono letti dal sorgente di darktable {{ dt_source_tag }}[^src]. Per `exposure` e `black level correction` il cursore mostra un intervallo ristretto (limite *soft*); con il clic destro si può digitare un valore fino al limite *hard*.

| Controllo | Limite hard | Cursore (soft) | Default del modulo | Note |
|-----------|-------------|----------------|--------------------|------|
| `mode` | manual / automatic | | manual | `automatic` solo su RAW[^manual] |
| `exposure` | da -18 a +18 EV | da -3 a +4 EV | 0 EV | Regolazione globale dell'esposizione, in EV[^manual][^src] |
| `black level correction` | da -1 a +1 | da -0,1 a +0,1 | 0 | Vedi l'avvertenza più sotto[^manual][^src] |
| `percentile` | da 0 a 100 % | | 50 % | Solo modalità automatica: posizione dell'istogramma da misurare; 50 % corrisponde alla mediana[^manual][^src] |
| `target level` | da -18 a +18 EV | | -4 EV | Solo modalità automatica: livello obiettivo in EV rispetto al punto bianco della fotocamera[^manual][^src] |
| `compensate camera exposure` | acceso / spento | | spento | Solo modalità manuale: rimuove la compensazione di esposizione registrata nei dati Exif[^manual][^src] |
| `highlight preservation mode` | acceso / spento | | acceso (nel parametro) | Appare solo se l'Exif indica una modalità che sottoespone il RAW per proteggere le alte luci (HDR, dynamic range expansion, highlight tone priority, HLG, AutoLightingOptimizer). Se attivo, ripristina l'esposizione trattenuta; il valore in EV è mostrato sul pulsante[^manual][^src] |

Il campo *picker* a destra del cursore `exposure` imposta l'esposizione in modo che la media dell'area selezionata raggiunga la luminosità obiettivo definita in *area exposure mapping*[^manual].

### Valori applicati automaticamente nel flusso scene-referred

Il default del modulo è 0 EV, ma con il flusso *scene-referred* attivo, sui RAW e per la **prima istanza** del modulo, darktable applica automaticamente un valore di partenza diverso. Il manuale riporta una correzione di **+0,7 EV**, pensata per dare uno schiarimento dei toni medi paragonabile a quello delle curve tonali interne alle fotocamere, e l'attivazione di `compensate camera exposure`[^workflow]. Nel sorgente {{ dt_source_tag }} la stessa regola imposta anche `black level correction` a -0,000244 (circa -2^-12) per i RAW a colori; sulle immagini monocromatiche l'esposizione resta a 0 EV e il nero a 0[^src]. Il manuale precisa che questi valori sono un punto di partenza ragionevole per molte fotocamere e possono essere sostituiti con un preset ad applicazione automatica se producono sistematicamente immagini scure[^workflow].

!!! warning "Non usare black level correction per aggiungere densità ai neri"
    Il controllo serve a recuperare valori RGB negativi. Usarlo per «scurire» i neri può spingere i colori quasi neri fuori gamut generando valori RGB negativi, con problemi nei moduli successivi della pipeline. Per aggiungere densità ai neri il manuale indica una curva tonale: ad esempio il cursore *relative black exposure* nella scheda *scene* di `filmic rgb`, oppure un *toe* più marcato in `base curve`[^manual].

## Area exposure mapping

La sezione *area exposure mapping* serve a uniformare l'esposizione di una serie di immagini. Si sviluppa un'immagine di riferimento, si copia lo stack di sviluppo sulle altre e si usa questa funzione per compensare le piccole variazioni di luce tra uno scatto e l'altro (una nuvola, riflessi diversi, l'imprecisione del diaframma meccanico)[^manual].

Si definisce una *luminosità obiettivo* per un'area di controllo (*control sample*): una parte del soggetto che deve avere luminosità costante oppure una superficie immobile e illuminata in modo uniforme. Poi si cerca la stessa luminosità nelle altre immagini[^manual].

1. **Impostare il target.** Due modi: inserire direttamente un valore L in CIE Lab 1976 se la luminosità dell'area è nota o attesa (grey card, color checker, un logo), oppure impostare l'*area mode* su *measure*, attivare il picker a destra del cursore `exposure` e disegnare un rettangolo sull'area di controllo. La colonna *input* mostra la luminosità misurata prima della correzione, la colonna *target* quella ottenuta con l'esposizione corrente[^manual].
2. **Far combaciare il target.** Quando si apre una nuova immagine, l'*area mode* torna automaticamente su *correction*: con il picker si riseleziona l'area di controllo e il modulo calcola e imposta l'esposizione necessaria a raggiungere la luminosità memorizzata[^manual].

Dettagli verificati sul manuale e sul sorgente[^manual][^src]:

- il cursore *lightness* va da 0 a 100 % (CIE Lab 1976); azzerandolo si torna a **50 %** (grigio medio), utile per portare rapidamente al grigio medio l'esposizione media di qualunque immagine;
- il valore target **non viene azzerato** quando si reimposta il modulo: resta memorizzato nella configurazione di darktable, anche per le sessioni e le immagini successive;
- la conversione da camera RGB a CIE Lab usa il profilo definito in `input color profile` e presuppone un segnale lineare (RAW). Su JPEG e PNG non funziona con il modulo nella posizione predefinita: occorre spostare `exposure` dopo `input color profile` o usare il preset di ordine dei moduli v3.0 per JPEG/non-RAW;
- tentare di far combaciare parti mobili del soggetto (per esempio un volto) tra fotogrammi è inaffidabile, perché l'illuminazione cambia legittimamente con l'orientamento;
- anche con lo stesso valore numerico, l'aspetto percepito può differire se cambia il rapporto tra zone chiare e scure dello sfondo.

## Uso nel flusso scene-referred

L'obiettivo non è «centrare l'istogramma», ma portare il soggetto a una luminosità percettivamente corretta. Nel flusso scene-referred il grigio medio è il riferimento attorno al quale lavora il resto della pipeline (nel manuale di `filmic rgb` il fulcro è al 18,45 % per impostazione predefinita)[^manual].

1. Attiva la modalità *color assessment* (**++ctrl+b++**): il manuale la descrive come una vista in cui l'immagine è circondata da un bordo grigio medio spesso, utile come contesto per valutare luminosità e colore[^assessment].
2. Regola `exposure` finché i toni medi del soggetto principale appaiono naturali.
3. Ignora per ora ombre profonde e alte luci: le gestiscono i moduli successivi (tone mapper, `highlight reconstruction`).
4. Per misurare un'area, usa il picker accanto al cursore `exposure` insieme ai valori di *area exposure mapping*.
5. Controlla il clipping con l'avviso di clipping del pannello inferiore e, per il file RAW, con l'avviso di sovraesposizione RAW[^manual-ui].

!!! example "Prova tu: trascina il cursore"
    --8<-- "snippets/sweep-exposure.md"

## Uso di exposure come sorgente di maschera

Un'istanza di `exposure` può fornire una **maschera raster** ad altri moduli che vengono dopo di essa nella pipeline. Il manuale spiega che una maschera raster è *collegata* alla sorgente, non copiata: se la maschera del modulo sorgente cambia, cambia anche quella raster. Nelle opzioni di fusione (*blend*) del modulo di destinazione si sceglie *add raster mask* e si indica il modulo sorgente; i moduli che vengono dopo nella pipeline non possono essere scelti come sorgente[^masks].

Un uso pratico è disegnare la forma una sola volta (per esempio su un'istanza di `exposure`) e riutilizzarla in altri moduli, invece di ridisegnarla ogni volta. Non è verificato sul manuale che una istanza lasciata a 0 EV funzioni come sorgente: prova sulla tua versione prima di costruirci un flusso.

## Domande frequenti

### Il cursore exposure sembra fermarsi a pochi EV

Il cursore mostra un intervallo ristretto (da -3 a +4 EV), ma il modulo accetta valori fino a ±18 EV: clic destro sul cursore e digita il valore[^manual][^src].

### Dopo l'esposizione, color calibration mostra artefatti cromatici

Una causa possibile è un uso improprio di `black level correction`, che può generare valori RGB negativi e creare problemi ai moduli successivi[^manual]. Riporta il controllo a un valore prossimo al default e usa il tone mapper per gestire i neri.

### L'esposizione automatica dà un risultato troppo chiaro con grandi zone scure

In modalità automatic il risultato dipende da `percentile` e `target level`: cambiando il percentile si cambia la parte dell'istogramma che viene portata al livello obiettivo[^manual]. Non esiste una combinazione di valori universale verificata: regola i due controlli sull'immagine, oppure usa *area exposure mapping* su una zona neutra e bene illuminata.

### Immagine troppo scura dopo aver alzato l'esposizione

Verifica che sia attivo un tone mapper e controlla come è impostato. L'esposizione agisce in lineare: il rapporto con la visualizzazione dipende dal modulo di tone mapping a valle.

## Preset integrati

| Preset | Effetto |
|---|---|
| **magic lantern defaults** | `mode = automatic`, `percentile = 50 %`, `target level = -4 EV`[^src] |
| **scene-referred default** | Disponibile solo con il flusso scene-referred; ha lo stesso contenuto dei valori applicati automaticamente (vedi sopra); applicato in automatico ai RAW[^src] |

Il nome del preset richiama il firmware Magic Lantern; l'uso previsto non è descritto nel manuale. Di fatto attiva la modalità automatica con i valori indicati[^src].

## Riferimenti visuali

![Interfaccia del modulo exposure (Esposizione) in darktable](../images/ui-exposure.png)
*Il modulo «exposure» (Esposizione) nell'interfaccia di darktable (vista darkroom).*

## Risorse

- [darktable User Manual: exposure](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/exposure/)

## Fonti

[^manual]: *darktable User Manual: exposure*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/exposure/)
[^src]: Sorgente di darktable {{ dt_source_tag }}, modulo `exposure` (parametri, intervalli, valori predefiniti e preset), [github.com](https://github.com/darktable-org/darktable/blob/release-5.6.2/src/iop/exposure.c)
[^workflow]: *darktable User Manual: processing preferences* (voce *auto-apply pixel workflow defaults*), [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/preferences-settings/processing/)
[^assessment]: *darktable User Manual: the darkroom view (color assessment)*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/darkroom/the-darkroom-view/)
[^manual-ui]: *darktable User Manual: the darkroom view (bottom panel: clipping warning, raw overexposed warning)*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/darkroom/the-darkroom-view/)
[^masks]: *darktable User Manual: raster masks*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/darkroom/masking-and-blending/masks/raster/)
