# Passa-alto (highpass)

Il modulo **highpass** isola le alte frequenze dell'immagine. È pensato soprattutto per essere usato insieme a un metodo di fusione: il manuale suggerisce per esempio «soft light» per una nitidezza high pass.[^manuale-highpass]

!!! warning "Modulo non più raccomandato"
    Il modulo esegue sfocature in Lab, con possibili effetti indesiderati, e non è più raccomandato. Il manuale indica il [contrast equalizer](contrast-equalizer.md) per la nitidezza fine e il [local contrast](local-contrast.md) per la nitidezza generale.[^manuale-highpass]

## Scheda tecnica

| | |
|---|---|
| **Scopo** | creativo |
| **Ingresso** | lineare o non lineare, Lab, scene-referred |
| **Elaborazione** | frequenziale, Lab |
| **Uscita** | speciale, Lab, scene-referred |

Dati dal manuale 5.6.[^manuale-highpass] Nel sorgente il modulo è nel gruppo *effetti* e supporta il blending.[^src-highpass]

## Controlli

| Controllo | Intervallo | Default | Descrizione |
|---|---|---|---|
| **sharpness** | 0–100 % | 50 % | Nitidezza del filtro |
| **contrast boost** | 0–100 % | 50 % | Incremento di contrasto |

Intervalli e default dal sorgente di darktable 5.6.2.[^src-highpass] Il modulo complementare è [lowpass](lowpass.md).

## Fonti

[^manuale-highpass]: Manuale utente darktable 5.6, *Module reference → processing modules → highpass* (§ 8.2.37).
[^src-highpass]: darktable 5.6.2, `src/iop/highpass.c`, tag `release-5.6.2`.
