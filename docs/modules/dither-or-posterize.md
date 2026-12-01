# Dither o posterizzazione (dither or posterize)

Il modulo **dither or posterize** riduce il banding che può comparire quando i dati interni di darktable (virgola mobile a 32 bit) vengono trasferiti in un formato di uscita a 8 o 16 bit, aggiungendo rumore casuale o distribuendo l'errore di quantizzazione. Può anche essere usato per ottenere effetti creativi di posterizzazione.[^manuale-dither]

## Scheda tecnica

| | |
|---|---|
| **Scopo** | correttivo, artistico |
| **Ingresso** | non lineare, RGB, display-referred |
| **Elaborazione** | non lineare, RGB |
| **Uscita** | non lineare, RGB, display-referred |

Dati dal manuale 5.6;[^manuale-dither] nel sorgente il modulo è nel gruppo *correzione/tecnico* e supporta il blending.[^src-dither]

## Quando serve

Il banding non dipende da un modulo in particolare, ma alcune operazioni lo favoriscono se producono un gradiente di luminosità. Il manuale suggerisce di valutare il dithering con [vignetting](vignetting.md) o [graduated density](graduated-density.md), soprattutto con ampie aree omogenee come un cielo senza nuvole, e di controllare il banding anche con le maschere a gradiente.[^manuale-dither]

Guardando da lontano un'immagine con dithering a bassissima profondità (per esempio «Floyd-Steinberg 1-bit B&W») si ha l'impressione di una scala di grigi omogenea. darktable lo imita nelle anteprime rimpicciolite (vista centrale, navigazione, miniature), dithering in un numero maggiore di livelli: per questo gli istogrammi (*scopes*), calcolati dalla finestra di navigazione, mostrano più livelli e non coincidono del tutto con l'immagine di uscita.[^manuale-dither]

## Controlli

**method** (default: *Floyd-Steinberg auto*)[^src-dither]

- **Floyd-Steinberg**: distribuisce sistematicamente gli errori di quantizzazione sui pixel vicini. Si può scegliere con alcune profondità tipiche (1-bit B&W e RGB, 2-bit grigio e RGB, 4-bit grigio e RGB, 6-bit grigio, 8-bit RGB, 16-bit RGB) oppure *auto*, che si adatta al formato di uscita.
- **random**: aggiunge solo un po' di casualità per spezzare le bande tonali nette.
- **posterization**: quantizza i valori in un numero indicato di livelli per canale (da 2 a 8) senza ridistribuire gli errori. Con due livelli per canale si hanno otto colori possibili, con tre livelli 27 (3×3×3), e così via. Per decidere quali pixel producono quali colori usa altri moduli (per esempio [tone equalizer](tone-equalizer.md) o [color balance rgb](color-balance-rgb.md)) o i metodi di fusione.[^manuale-dither]

**damping** (solo metodo *random*): livello di rumore casuale aggiunto, espresso come fattore di smorzamento su base 10·log₂. Intervallo −200…0 dB, default −100 dB.[^src-dither] Il manuale indica −80 come valore adatto a un'uscita a 8 bit (corrisponde a una variazione massima di uno dei 256 livelli) e −160 per un'uscita a 16 bit.[^manuale-dither]

## Fonti

[^manuale-dither]: Manuale utente darktable 5.6, *Module reference → processing modules → dither or posterize* (§ 8.2.27).
[^src-dither]: darktable 5.6.2, `src/iop/dither.c`, tag `release-5.6.2`.
