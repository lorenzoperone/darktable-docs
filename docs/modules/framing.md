# Cornice (framing)

Il modulo **framing** aggiunge bordi o margini pieni attorno all'immagine. La cornice è composta da un bordo (di un colore a scelta) e da una linea di cornice all'interno del bordo (di un secondo colore), con varie opzioni per geometria e colore.[^manuale-framing]

## Scheda tecnica

| | |
|---|---|
| **Scopo** | creativo |
| **Ingresso** | lineare o non lineare, RGB, display-referred |
| **Elaborazione** | geometrica, RGB |
| **Uscita** | lineare o non lineare, RGB, display-referred |

Dati dal manuale 5.6.[^manuale-framing] Nel sorgente il modulo sta nel gruppo *effetti*, ha le guide e termini di ricerca alternativi «borders» e «expand canvas».[^src-borders] Per aggiungere solo spazio vuoto su lati scelti vedi [enlarge canvas](enlarge-canvas.md).

## Controlli

| Controllo | Intervallo | Default | Descrizione |
|---|---|---|---|
| **border size** | 0–50 % | 10 % | Dimensione della cornice come percentuale dell'immagine sottostante; il tooltip precisa che si basa sulla dimensione scelta con *basis* (auto, width, height, shorter, longer) |
| **aspect** | elenco di proporzioni | constant border | Proporzioni dell'uscita (immagine più cornice). Con clic destro sul cursore inserisci una proporzione personalizzata, per esempio «6:5» |
| **orientation** | auto · portrait · landscape | auto | Orientamento della cornice; *auto* sceglie il più ragionevole in base all'immagine |
| **horizontal position** / **vertical position** | center, 1/3, 3/8, 5/8, 2/3, custom | center | Dove si colloca l'immagine; con clic destro inserisci un rapporto «x/y» |
| **frame line size** | 0–100 % | 0 % | Dimensione della linea di cornice, relativa al bordo nel punto più stretto |
| **frame line offset** | 0–100 % | 50 % | Posizione della linea rispetto all'immagine: 0 % la fa toccare l'immagine, 100 % il bordo esterno |
| **border color** / **frame line color** | colore | bianco / nero | Selettori di colore (con scelta tra colori comuni, definizione in RGB e contagocce dall'immagine) |
| **show guides** | — | — | Mostra le guide quando il modulo è attivo |

Descrizioni dal manuale;[^manuale-framing] intervalli, default e opzioni dal sorgente di darktable 5.6.2.[^src-borders] Con *frame line size* a zero la linea non compare. Le proporzioni disponibili comprendono, tra le altre, image, 3:1, CinemaScope 2.39:1, 2:1, 16:9, golden cut, 3:2, A4, DIN, 4:3, US Letter, 5:4, square, constant border e custom.[^src-borders]

Il modulo include i preset **15:10 postcard white** e **15:10 postcard black**.[^src-borders]

## Fonti

[^manuale-framing]: Manuale utente darktable 5.6, *Module reference → processing modules → framing* (§ 8.2.32).
[^src-borders]: darktable 5.6.2, `src/iop/borders.c`, tag `release-5.6.2`.
