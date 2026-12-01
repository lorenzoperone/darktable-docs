# Colorize (colorize)

Il modulo **colorize** aggiunge all'immagine uno strato di colore uniforme.[^manuale-colorize]

## Scheda tecnica

| | |
|---|---|
| **Scopo** | creativo |
| **Ingresso** | lineare o non lineare, Lab, display-referred |
| **Elaborazione** | non lineare, Lab |
| **Uscita** | non lineare, Lab, display-referred |

Dati dal manuale 5.6.[^manuale-colorize] Nel sorgente il modulo sta nei gruppi *effetti* e *grading* e supporta il blending.[^src-colorize]

## Controlli

| Controllo | Intervallo | Default | Descrizione |
|---|---|---|---|
| **hue** | 0–360° | 0° | Tinta dello strato di colore |
| **saturation** | 0–100 % | 50 % | Saturazione dei toni dell'ombra |
| **lightness** | 0–100 % | 50 % | Luminosità dello strato di colore |
| **source mix** | 0–100 % | 50 % | Come la luminosità dell'immagine di partenza si mescola con lo strato di colore. A zero si ottiene un piano di colore uniforme |

Descrizioni dal manuale;[^manuale-colorize] intervalli e default dal sorgente di darktable 5.6.2.[^src-colorize] Per un viraggio più articolato a ombre e luci separate vedi [color balance rgb](color-balance-rgb.md).

## Fonti

[^manuale-colorize]: Manuale utente darktable 5.6, *Module reference → processing modules → colorize* (§ 8.2.19).
[^src-colorize]: darktable 5.6.2, `src/iop/colorize.c`, tag `release-5.6.2`.
