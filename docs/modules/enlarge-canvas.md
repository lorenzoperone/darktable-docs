# Ingrandisci tela (enlarge canvas)

Il modulo **enlarge canvas** aggiunge spazio vuoto a sinistra, in alto, a destra o in basso, riempiendo l'area aggiunta con il colore scelto.[^manuale-canvas]

## Scheda tecnica

| | |
|---|---|
| **Scopo** | correttivo e creativo |
| **Ingresso** | lineare, RGB, scene-referred |
| **Elaborazione** | lineare, RGB |
| **Uscita** | lineare, RGB, scene-referred |

Dati dal manuale 5.6.[^manuale-canvas] Nel sorgente il modulo sta nei gruppi *effetti* e *base/tecnico*.[^src-canvas]

## Controlli

| Controllo | Intervallo | Default | Descrizione |
|---|---|---|---|
| **percent left** | 0–100 % | 0 % | Ingrandimento a sinistra |
| **percent right** | 0–100 % | 0 % | Ingrandimento a destra |
| **percent top** | 0–100 % | 0 % | Ingrandimento in alto |
| **percent bottom** | 0–100 % | 0 % | Ingrandimento in basso |
| **color** | green · red · blue · black · white | — | Colore con cui riempire l'area aggiunta |

Descrizioni dal manuale;[^manuale-canvas] intervalli e opzioni dal sorgente di darktable 5.6.2.[^src-canvas] Per una cornice con bordo e linea di colori diversi e proporzioni controllate usa invece [framing](framing.md).

## Fonti

[^manuale-canvas]: Manuale utente darktable 5.6, *Module reference → processing modules → enlarge canvas* (§ 8.2.28).
[^src-canvas]: darktable 5.6.2, `src/iop/enlargecanvas.c`, tag `release-5.6.2`.
