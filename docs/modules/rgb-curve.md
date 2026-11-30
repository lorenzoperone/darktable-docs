# Curva RGB (rgb curve)

Il modulo **rgb curve** modifica i toni dell'immagine con curve applicate nello spazio RGB, in modalità collegata (una sola curva per i tre canali) o indipendente (curve separate per R, G e B).[^manuale-rgb-curve]

!!! info "Modulo display-referred"
    Secondo la scheda tecnica l'ingresso è «lineare, RGB, display-referred» e l'uscita «lineare, RGB, display-referred».[^src-rgbcurve]

## Panoramica

Il modulo è molto simile a **tone curve**, ma lavora in RGB anziché in Lab, nello spazio ProPhoto RGB.[^manuale-rgb-curve] Il manuale ricorda che il contrasto in RGB desatura le alte luci e aumenta la saturazione nelle ombre, ma che è il metodo più affidabile ed è lo standard nella maggior parte del software.[^manuale-rgb-curve]

Il primo selettore (a sinistra) mostra i valori campionati nel grafico; con Ctrl+clic o clic destro si campiona un'area. I valori Lab di ingresso e uscita compaiono in alto a sinistra del widget.[^manuale-rgb-curve]

Un secondo selettore (a destra) crea automaticamente nuovi nodi in base all'area campionata: trascinando si ottiene una curva piatta, con Ctrl+trascinamento una curva positiva, con Maiusc+trascinamento una curva negativa.[^manuale-rgb-curve][^src-rgbcurve]

## Scheda tecnica

| Voce | Valore |
|------|--------|
| Descrizione | alterare i toni dell'immagine tramite curve nello spazio colore RGB |
| Scopo | correttivo e creativo |
| Ingresso | lineare, RGB, display-referred |
| Elaborazione | non lineare, RGB |
| Uscita | lineare, RGB, display-referred |
| Gruppi | tone, grading |

Fonte dei dati: `description()` e gruppi del modulo.[^src-rgbcurve]

## Quando usarlo nel flusso scene-referred

Essendo un modulo display-referred, si colloca dopo il tone mapping scene-referred, come rifinitura del contrasto o del bilanciamento per canale. Il manuale non indica per questo modulo un'alternativa moderna specifica.

## Parametri

| Controllo | Valori | Default | Note |
|-----------|--------|---------|------|
| **mode** | RGB, linked channels · RGB, independent channels | RGB, linked channels | In modalità indipendente le curve R, G e B sono regolabili separatamente.[^manuale-rgb-curve][^src-rgbcurve] |
| **interpolation method** | tre metodi (cubic spline, centripetal, monotonic) | monotonic | Da cambiare se compaiono oscillazioni o cuspidi.[^src-rgbcurve] |
| **compensate middle gray** | attivo / disattivo | disattivo | Cambia la visualizzazione dell'istogramma e della curva (grigio medio a 0,5); non altera l'elaborazione.[^manuale-rgb-curve][^src-rgbcurve] |
| **preserve colors** | none · luminance · max RGB · average RGB · sum RGB · norm RGB · basic power | luminance | Metodo di conservazione del colore nell'applicare il contrasto.[^src-rgbcurve] |

Ogni curva parte con due nodi (diagonale identità) e ammette al massimo 20 nodi.[^src-rgbcurve]

## Preset

Il modulo include questi preset: contrast | compression, linear (gamma 1.0), contrast | medium (linear), contrast | high (linear), contrast | medium (gamma 2.2), contrast | high (gamma 2.2), non-contrast curve | gamma 2.0, non-contrast curve | gamma 0.5, non-contrast curve | logarithm (base 2), non-contrast curve | exponential (base 2).[^src-rgbcurve]

## Note d'uso

- «RGB, linked channels» applica la curva a tutti e tre i canali; «RGB, independent channels» permette di dare dominanti o correggere un singolo canale.[^manuale-rgb-curve]
- Se vedi oscillazioni o cuspidi, cambia l'interpolazione: cubic spline è più morbido ma oscilla con nodi molto vicini; centripetal evita cuspidi ma è meno morbido; monotonic è più accurato per funzioni analitiche (log, gamma, exp).[^src-rgbcurve]

## Fonti

[^manuale-rgb-curve]: darktable 5.6 user manual, module reference, «rgb curve»..
[^src-rgbcurve]: darktable 5.6.2, `src/iop/rgbcurve.c` (tag `release-5.6.2`): `description()`, `dt_iop_rgbcurve_params_t`, preset e `gui_init()`; `src/common/rgb_norms.h` per le voci di `preserve colors`.
