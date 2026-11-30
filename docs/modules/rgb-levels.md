# Livelli RGB (rgb levels)

Il modulo **rgb levels** regola i punti di nero, grigio medio e bianco nello spazio RGB, trascinando tre maniglie su un istogramma.[^manuale-rgb-levels]

!!! info "Modulo display-referred"
    Secondo la scheda tecnica l'ingresso è «lineare, RGB, display-referred» e l'uscita «non lineare, RGB, display-referred».[^src-rgblevels]

## Panoramica

Il modulo è simile a `levels`, che lavora in Lab.[^manuale-rgb-levels] Mostra l'istogramma dell'immagine e tre barre con maniglie: si trascinano per modificare nero, grigio medio e bianco sulla luminosità (modalità «RGB, linked channels») oppure separatamente per ciascun canale R, G, B («RGB, independent channels»).[^manuale-rgb-levels]

- Portare le barre del nero e del bianco sui bordi sinistro e destro dell'istogramma fa occupare all'immagine tutta la gamma tonale disponibile e ne aumenta il contrasto.[^manuale-rgb-levels]
- Spostare la barra centrale modifica i mezzitoni: a sinistra l'immagine si schiarisce, a destra si scurisce. È ciò che comunemente si chiama modifica della gamma.[^manuale-rgb-levels]

Sono disponibili tre selettori per campionare dall'immagine il punto di nero, di bianco e di grigio.[^manuale-rgb-levels][^src-rgblevels]

## Scheda tecnica

| Voce | Valore |
|------|--------|
| Descrizione | regolare i punti di nero, bianco e grigio medio nello spazio colore RGB |
| Scopo | correttivo e creativo |
| Ingresso | lineare, RGB, display-referred |
| Elaborazione | non lineare, RGB |
| Uscita | non lineare, RGB, display-referred |
| Gruppi | tone, grading |

Fonte dei dati: `description()` e gruppi del modulo.[^src-rgblevels]

## Quando usarlo nel flusso scene-referred

Come gli altri moduli display-referred, va usato dopo il tone mapping scene-referred, per impostare nero e bianco finali dell'immagine. Il manuale non indica un'alternativa moderna specifica per questo modulo.

## Parametri

| Controllo | Valori | Default | Note |
|-----------|--------|---------|------|
| **mode** | RGB, linked channels · RGB, independent channels | RGB, linked channels | Una sola regolazione per tutti i canali, oppure una per R, G e B.[^manuale-rgb-levels][^src-rgblevels] |
| **preserve colors** | none · luminance · max RGB · average RGB · sum RGB · norm RGB · basic power | luminance | Usato in modalità «RGB, linked channels».[^manuale-rgb-levels][^src-rgblevels] |
| **auto** | pulsante | — | Regola automaticamente nero e bianco e pone il grigio esattamente a metà tra i due.[^manuale-rgb-levels][^src-rgblevels] |
| **auto region** | selettore d'area | — | Come **auto**, ma su una regione definita dall'utente (trascina per disegnare l'area, clic destro per annullare).[^manuale-rgb-levels][^src-rgblevels] |
| **livelli (nero, grigio, bianco)** | 0 – 1 per ciascun canale | 0 – 0,5 – 1 | Posizioni delle tre maniglie; per ogni canale si impostano trascinando.[^src-rgblevels] |

## Note d'uso

- Con condizioni particolari, in particolare sorgenti luminose blu molto sature, il modulo può generare artefatti di pixel neri; il manuale rimanda all'opzione «gamut clipping» del modulo input color profile per attenuare il problema.[^manuale-rgb-levels]
- Per correggere un canale alla volta (per esempio una dominante) passa a «RGB, independent channels» e usa le schede R, G, B.[^manuale-rgb-levels][^src-rgblevels]

## Fonti

[^manuale-rgb-levels]: darktable 5.6 user manual, module reference, «rgb levels»..
[^src-rgblevels]: darktable 5.6.2, `src/iop/rgblevels.c` (tag `release-5.6.2`): `description()`, `dt_iop_rgblevels_params_t`, `init()` e `gui_init()`; `src/common/rgb_norms.h` per le voci di `preserve colors`.
