# Zone colore (color zones)

Il modulo **zone colore** (*color zones*) modifica in modo selettivo luminosità, chroma e tonalità dei pixel, scegliendo i pixel da trattare in base alla loro stessa luminosità, chroma o tonalità.[^manuale-color-zones] Lavora nello spazio CIE LCh, che separa ogni pixel in componenti di lightness, chroma e hue, e usa tre curve per intervenire su ciascuna componente.[^manuale-color-zones]

!!! warning "Da usare con cautela"
    Il manuale avverte che le transizioni tra i colori possono non essere graduali, e indica come alternativa il modulo **color balance rgb** con una maschera parametrica.[^manuale-color-zones]

## Panoramica

Prima si sceglie con quale criterio selezionare i pixel (parametro *select by*: lightness, chroma o hue, quest'ultimo è il default). L'intervallo di valori scelto compare sull'asse orizzontale delle tre curve, accessibili dalle schede *lightness*, *chroma* e *hue*.[^manuale-color-zones][^src-colorzones]

- **lightness**: alzare o abbassare la curva in un punto schiarisce o scurisce i pixel che corrispondono a quella posizione (per esempio scurire il blu di un cielo).[^manuale-color-zones]
- **chroma**: alzare la curva rende i pixel più colorati, abbassarla li desatura.[^manuale-color-zones]
- **hue**: alzare o abbassare la curva sposta la tonalità dei pixel selezionati, permettendo di sostituire un colore con un altro.[^manuale-color-zones]

Cambiando il criterio *select by* tutte le curve tornano al loro stato predefinito (linee orizzontali). Per lavorare su più intervalli occorre creare più istanze del modulo.[^manuale-color-zones]

## Scheda tecnica

| | |
|---|---|
| **Descrizione** | modifica selettivamente tonalità, chroma e luminosità dei pixel |
| **Scopo** | creativo |
| **Ingresso** | lineare o non lineare, Lab, display-referred |
| **Elaborazione** | non lineare, Lab |
| **Uscita** | non lineare, Lab, display-referred |

Fonte: `description()` nel sorgente e manuale 5.6.[^src-colorzones][^manuale-color-zones] Il modulo è disattivato per impostazione predefinita e appartiene ai gruppi colore e grading.[^src-colorzones]

## Quando usarlo nel flusso scene-referred

Il modulo lavora in Lab display-referred, quindi si colloca dopo il tone mapping e non fa parte del nucleo scene-referred. Per correzioni di colore selettive nel flusso moderno il manuale rimanda a **color balance rgb** con maschera parametrica.[^manuale-color-zones] Il modulo **color equalizer** (equalizzatore colore) è l'alternativa più recente per lo stesso tipo di intervento; il manuale 5.6 usato per questa pagina, nella sezione di color zones, non lo cita esplicitamente, quindi la scelta va valutata caso per caso.

Zone colore resta utile per interventi mirati e semplici, per esempio scurire un cielo blu, desaturare un singolo colore o spostare una tonalità, tenendo presente che le curve vanno spesso combinate con maschere disegnate o parametriche per isolare l'effetto.[^manuale-color-zones]

## Parametri

| Parametro | Intervallo | Default | Note |
|-----------|------------|---------|------|
| **select by** | lightness / chroma / hue | hue | Asse orizzontale delle curve; cambiarlo azzera le curve.[^src-colorzones][^manuale-color-zones] |
| **process mode** | smooth / strong | smooth | La modalità *smooth* è meno soggetta ad artefatti.[^src-colorzones][^manuale-color-zones] |
| **mix** | da -200% a 200% | 0% | Intensità complessiva dell'effetto; il cursore è mostrato in %.[^src-colorzones] |
| **interpolation method** | scelta di un metodo | n/d | Definisce come la curva è interpolata tra i nodi; cambiarlo se compaiono oscillazioni o cuspidi.[^src-colorzones][^manuale-color-zones] |
| **edit by area** | casella | disattivata | Se attivata, ripristina la modalità «edit by area», simile alle curve dei moduli wavelet.[^manuale-color-zones] |
| **curve (lightness, chroma, hue)** | fino a 20 nodi per curva | curve orizzontali | Il numero massimo di nodi è definito nel sorgente.[^src-colorzones] |

## Note d'uso

- **Selettori (picker)**: il selettore di sinistra mostra con una linea scura dove cade un pixel sull'asse orizzontale; con Ctrl+clic o clic destro si sceglie un'area rettangolare e se ne vede l'intervallo ombreggiato con la mediana. Il selettore di destra fa lo stesso e in più aggiunge automaticamente punti di controllo alla curva: Ctrl crea una curva positiva, Maiusc una negativa.[^manuale-color-zones]
- **Visualizzazione maschera**: l'opzione di visualizzazione evidenzia in giallo i pixel interessati dalle modifiche.[^manuale-color-zones]
- **Preset integrati**: il sorgente definisce i preset «B&W: with red», «B&W: with skin tones», «polarizing filter», «natural skin tones», «B&W: film» e «HSL base setting».[^src-colorzones]
- **Interpolazione**: se le curve mostrano oscillazioni o cuspidi, il sorgente suggerisce di cambiare metodo; la spline cubica è più morbida ma può oscillare con nodi ravvicinati, il metodo centripeto evita cuspidi ma è meno morbido, il monotono è adatto a funzioni analitiche pure.[^src-colorzones]

## Fonti

[^manuale-color-zones]: Manuale utente darktable 5.6, sezione *color zones* (processing modules): https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-zones/
[^src-colorzones]: Sorgente darktable 5.6.2, `src/iop/colorzones.c` (tag `release-5.6.2`): https://github.com/darktable-org/darktable/blob/release-5.6.2/src/iop/colorzones.c
