# Curva tonale (tone curve)

Il modulo **tone curve** modifica i toni dell'immagine tramite curve: una curva per la luminanza (canale L) e, in una delle modalità, due curve per i canali cromatici a e b. È lo strumento classico per aggiungere contrasto con una curva a «S» o per spostare nero e bianco.[^manuale-tone-curve]

!!! info "Modulo display-referred"
    Secondo la scheda tecnica l'ingresso è «lineare o non lineare, Lab, display-referred» e l'uscita è «non lineare, Lab, display-referred».[^src-tonecurve] Nel flusso *scene-referred* non è lo strumento primario per il tone mapping (vedi sotto).

## Panoramica

Il modulo è molto simile a **rgb curve**, ma elabora l'immagine nello spazio Lab.[^manuale-tone-curve] Il punto di grigio medio del grafico è sempre al 50%, qualunque sia lo spazio colore scelto; nelle modalità XYZ e RGB i controlli vengono convertiti nello spazio pertinente prima dell'applicazione e il grigio medio viene rimappato dal 50% al 18%.[^manuale-tone-curve]

Il selettore (picker) mostra sull'istogramma i valori campionati; in alto a sinistra del grafico compaiono i valori Lab di ingresso e uscita nel punto o nell'area scelti.[^manuale-tone-curve]

## Scheda tecnica

| Voce | Valore |
|------|--------|
| Descrizione | alterare i toni dell'immagine tramite curve |
| Scopo | correttivo e creativo |
| Ingresso | lineare o non lineare, Lab, display-referred |
| Elaborazione | non lineare, Lab |
| Uscita | non lineare, Lab, display-referred |
| Gruppi | tone, grading |

Fonte dei dati: `description()` e gruppi del modulo.[^src-tonecurve]

## Quando usarlo nel flusso scene-referred

Poiché il modulo è display-referred, ha senso usarlo dopo il tone mapping scene-referred, per rifinire il contrasto finale, più che per comprimere la gamma dinamica della scena.

Il manuale indica che **tone equalizer** sostituisce la necessità di altri moduli di tone mapping, tra cui `shadows and highlights` e `tone curve`: lavora in RGB lineare e usa una maschera per guidare schiarimenti e scurimenti preservando il contrasto locale.[^manuale-tone-curve] Se l'obiettivo è schiarire o scurire zone tonali della scena, la scelta moderna è quindi **tone equalizer**.

Per il contrasto globale in RGB, il manuale segnala che la modalità «RGB, linked channels» fa comportare il modulo in modo simile a **base curve**, con la differenza che quest'ultimo lavora nello spazio RGB della fotocamera.[^manuale-tone-curve]

## Parametri

| Controllo | Valori | Default | Note |
|-----------|--------|---------|------|
| **color space** | Lab, linked channels · Lab, independent channels · XYZ, linked channels · RGB, linked channels | RGB, linked channels | Spazio in cui agisce la curva.[^src-tonecurve] |
| **preserve colors** | none · luminance · max RGB · average RGB · sum RGB · norm RGB · basic power | average RGB | Visibile solo con «RGB, linked channels».[^src-tonecurve] |
| **interpolation method** | tre metodi (cubic spline, centripetal, monotonic) | monotonic | Da cambiare se compaiono oscillazioni o cuspidi nella curva.[^src-tonecurve] |
| **scale for graph** | 0 – 40 | 0 | Solo visualizzazione del grafico; non modifica l'elaborazione.[^src-tonecurve] |

Curve di default: L con due nodi (0,0) e (1,1); a e b con tre nodi (0,0), (0,5; 0,5) e (1,1). Ogni curva ammette al massimo 20 nodi.[^src-tonecurve]

### Spazi colore

- **Lab, linked channels**: è disponibile solo la curva L. La correzione di saturazione è calcolata automaticamente per ogni pixel dalla correzione di contrasto applicata alla luminanza; funziona meglio con correzioni lievi e diventa meno accurata quando il contrasto viene alterato molto.[^manuale-tone-curve]
- **Lab, independent channels**: controllo indipendente su luminanza (L) e crominanza (a/b). Le curve a e b compaiono solo in questa modalità.[^manuale-tone-curve][^src-tonecurve]
- **XYZ, linked channels**: applica la curva L ai tre canali in XYZ. Il manuale avverte di un leggero spostamento di tonalità verso il giallo e suggerisce il metodo di fusione `coloradjustment` per regolare la scalatura automatica del chroma.[^manuale-tone-curve]
- **RGB, linked channels**: lavora in ProPhoto RGB e applica la curva L ai tre canali RGB. Il manuale ricorda che il contrasto in RGB desatura le alte luci e aumenta la saturazione nelle ombre, ma è il metodo più affidabile ed è lo standard nella maggior parte del software.[^manuale-tone-curve]

### Curva L

L'asse orizzontale è la luminosità in ingresso, quello verticale la luminosità in uscita. La diagonale predefinita non cambia nulla; una curva sopra la diagonale schiarisce, sotto scurisce, una curva a «S» aumenta il contrasto. Spostare i punti finali della diagonale equivale a cambiare i punti di nero e bianco, come nel modulo `levels`.[^manuale-tone-curve]

### Curve a e b

Disponibili solo in «Lab, independent channels». Valori a positivi corrispondono a magenta, negativi a verde; valori b positivi a giallo, negativi a blu. Spostare il centro della curva dà una dominante: a verso l'alto magenta, a verso il basso verde, b verso l'alto giallo, b verso il basso blu. Aumentare o ridurre la pendenza senza spostare il centro aumenta o riduce la saturazione del canale.[^manuale-tone-curve]

## Preset

Il modulo include questi preset: contrast compression, gamma 1.0 (linear), contrast - med (linear), contrast - high (linear), contrast - med (gamma 2.2), contrast - high (gamma 2.2), gamma 2.0, gamma 0.5, logarithm (base 2), exponential (base 2).[^src-tonecurve]

## Note d'uso

- Se vedi oscillazioni o cuspidi, cambia il metodo di interpolazione: cubic spline dà curve più morbide ma oscilla con nodi molto ravvicinati; centripetal evita cuspidi e oscillazioni con nodi vicini ma è meno morbido; monotonic è più accurato per funzioni analitiche (log, gamma, exp).[^src-tonecurve]
- Per intervenire sul solo colore con la curva L bloccata, passa a «Lab, independent channels»; nelle modalità «linked» le curve a e b non hanno effetto e non sono mostrate.[^src-tonecurve]

## Fonti

[^manuale-tone-curve]: darktable 5.6 user manual, module reference, «tone curve»..
[^src-tonecurve]: darktable 5.6.2, `src/iop/tonecurve.c` (tag `release-5.6.2`): `description()`, `dt_iop_tonecurve_params_t`, `init()`, preset e `gui_init()`; `src/common/rgb_norms.h` per le voci di `preserve colors`.
