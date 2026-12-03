# Esposizione e calibrazione colore

Dopo le correzioni tecniche automatiche (lente, denoise, demosaic), i primi due interventi manuali nel flusso scene-referred sono l'**ancoraggio dell'esposizione** e la **calibrazione cromatica**.

## Il modulo exposure

Nel flusso scene-referred il modulo `exposure` ha un compito preciso: fissare la luminosità globale dell'immagine, in particolare dei toni medi, prima che il tone mapper comprima la gamma dinamica. In un sistema lineare il grigio medio (18,45 % nel fulcro predefinito di `filmic rgb`) è il riferimento attorno al quale ruota l'elaborazione successiva[^manual-exposure][^manual-filmic].

I controlli, i limiti e i valori predefiniti sono descritti nella pagina del [modulo exposure](../modules/exposure.md); qui il metodo.

### Procedura operativa

1. Attiva la modalità di valutazione colore (++cmd+b++, ++ctrl+b++ su Linux e Windows): l'immagine viene circondata da un bordo grigio medio spesso, che dà un contesto neutro per valutare luminosità e colore[^manual-ui].
2. Regola il cursore `exposure` finché i toni medi del soggetto principale appaiono naturali.
3. Ignora temporaneamente alte luci bruciate e ombre profonde: le gestiscono i moduli successivi (tone mapper, `highlight reconstruction`).
4. Se non sei sicuro, usa il picker a destra del cursore: disegna un rettangolo sul soggetto, e l'esposizione viene impostata in modo che la media dell'area raggiunga la luminosità obiettivo di *area exposure mapping* (50 % per impostazione predefinita, cioè grigio medio)[^manual-exposure].

!!! tip "Scorciatoia"
    Il sorgente registra `e` come scorciatoia del cursore `exposure`: tieni premuto ++e++ e usa la rotella del mouse[^src].

!!! important "L'esposizione è una scelta artistica"
    Un'immagine high-key avrà il grigio medio più chiaro, una low-key più scuro. L'obiettivo non è che l'istogramma sia «centrato», ma che il soggetto principale abbia la luminosità percettivamente giusta.

### Il valore di partenza

Con il flusso scene-referred attivo, la prima istanza di `exposure` su un RAW parte da **+0,7 EV** (invece del default 0 EV del modulo) con `compensate camera exposure` attivo. Il manuale lo presenta come un punto di partenza ragionevole, sostituibile con un preset ad applicazione automatica se per la tua fotocamera produce immagini sistematicamente scure[^manual-processing]. Il cursore mostra di default da -3 a +4 EV; con il clic destro si possono digitare valori fino a ±18 EV[^src].

!!! warning "Non usare black level correction per scurire i neri"
    Il controllo serve a recuperare valori RGB negativi, non ad aggiungere densità ai neri. Per quello serve il tone mapper (ad esempio *relative black exposure* nella scheda *scene* di `filmic rgb`)[^manual-exposure].

### Esposizione automatica e serie di immagini

Il modulo ha due modalità: *manual* e *automatic* (solo RAW). In *automatic* darktable porta un percentile dell'istogramma a un livello obiettivo rispetto al punto bianco della fotocamera; il manuale la indica come utile per modificare molte immagini in modo che abbiano la stessa esposizione, ad esempio per il deflickering dei time-lapse[^manual-exposure].

Per una serie con luce leggermente variabile l'alternativa è *area exposure mapping*: si sviluppa un'immagine di riferimento, si misura la luminosità di un'area di controllo (soggetto costante o superficie immobile e uniformemente illuminata), si copia lo stack sulle altre immagini e si riseleziona la stessa area su ciascuna. Il modulo calcola l'esposizione necessaria per raggiungere la luminosità memorizzata[^manual-exposure]. Un esempio numerico ricavato da un video non è riportato: i valori dipendono dalla serie.

### Maschere

`exposure` supporta maschere disegnate e parametriche e si può usare in più istanze, con maschere diverse, per correzioni locali: schiarire il soggetto, scurire un cielo, simulare un filtro graduato o una vignettatura. I valori (EV, sfumatura, opacità) dipendono interamente dall'immagine e vanno scelti a vista. Per le regole di costruzione e di combinazione delle maschere vedi il manuale[^manual-masks].

## Correzioni tecniche preliminari

Prima dell'esposizione manuale conviene che alcuni moduli tecnici siano già a posto:

| Modulo | Azione | Note |
|--------|--------|------|
| `raw black/white point` | Non toccare | Fa parte della pipeline di base |
| `white balance` | Lasciare su *camera reference* | Con `color calibration` il manuale prescrive questa impostazione, e i due moduli segnalano eventuali incoerenze[^manual-processing] |
| `demosaic` | Valutare *capture sharpening* | Lavora dentro il modulo demosaic, sui dati CFA del RAW[^manual-demosaic] |
| `lens correction` | Applicare presto | Le correzioni geometriche alterano la posizione dei pixel, quindi conviene applicarle prima di disegnare le maschere |
| `denoise (profiled)` | Attivare prima dei selettori automatici | Il rumore può disturbare le misure del picker |

!!! danger "Non modificare i moduli disabilitati"
    I moduli grigi (*raw black/white point*, *input/output color profile*) fanno parte della pipeline di base. Lasciali com'è.

## Calibrazione del colore

La gestione del colore in darktable nel flusso scene-referred coinvolge due moduli, `white balance` e `color calibration`[^manual-processing]:

1. **white balance**: resta su *camera reference* (temperatura al punto bianco di riferimento della fotocamera, D65 o simile) quando si usa `color calibration`;
2. **color calibration** (scheda CAT): adattamento cromatico con la trasformata CAT16 della CIE.

> *Color calibration provides a more accurate white balance than the legacy white balance module using the CAT16 chromatic adaptation transform from the CIE.*[^manual-colorcal]

I dettagli (metodi di rilevamento dell'illuminante, picker CCT, canali) sono nella pagina [color calibration](../modules/color-calibration.md). Con i due moduli impostati come prescritto si può comunque rilevare il bilanciamento del bianco da un'area dell'immagine con il picker CCT della scheda CAT[^manual-processing].

## Domande frequenti

### Dopo aver alzato l'esposizione l'immagine rimane scura

L'esposizione agisce in lineare. Come appare il risultato dipende dal tone mapper a valle (`filmic rgb`, `sigmoid` o `agx`): verifica che ce ne sia uno attivo e controlla le sue impostazioni.

### Il picker del modulo exposure non reagisce

Il picker a destra del cursore `exposure` imposta l'esposizione in base alla media dell'area selezionata e al valore di *lightness* di *area exposure mapping*. Verifica che stia misurando l'area che intendi e di che modalità si tratta (*measure* o *correction*)[^manual-exposure].

### La maschera non si vede

Controlla l'opacità del modulo e la visualizzazione della maschera nelle opzioni di fusione: sono controlli distinti. Per i dettagli vedi il manuale[^manual-masks].

## Fonti

[^manual-exposure]: *darktable User Manual: exposure*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/exposure/)
[^manual-filmic]: *darktable User Manual: filmic rgb*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/filmic-rgb/)
[^manual-colorcal]: *darktable User Manual: color calibration*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-calibration/)
[^manual-demosaic]: *darktable User Manual: demosaic*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/demosaic/)
[^manual-processing]: *darktable User Manual: processing preferences*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/preferences-settings/processing/)
[^manual-ui]: *darktable User Manual: the darkroom view (color assessment)*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/darkroom/the-darkroom-view/)
[^manual-masks]: *darktable User Manual: masking and blending*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/darkroom/masking-and-blending/)
[^src]: Sorgente di darktable {{ dt_source_tag }}, modulo `exposure`, [github.com](https://github.com/darktable-org/darktable/blob/release-5.6.2/src/iop/exposure.c)
