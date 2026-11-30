# Monocromatico (monochrome)

Il modulo **monochrome** converte rapidamente un'immagine in bianco e nero usando un filtro colorato virtuale.[^manuale-monochrome] L'effetto è analogo a quello di fotografare in b/n attraverso un filtro colorato tradizionale: i colori vicini al filtro vengono resi più chiari, quelli lontani più scuri.

!!! warning "Per il b/n scene-referred esistono alternative migliori"
    Il manuale precisa che, pur essendo facile da usare, il modulo di solito è superato in qualità dai preset di emulazione pellicola del modulo **color calibration**.[^manuale-monochrome] Vedi [color calibration](color-calibration.md).

## Scheda tecnica

| Voce | Valore |
|---|---|
| Descrizione | convertire rapidamente un'immagine in bianco e nero con un filtro colorato variabile |
| Scopo | creativo |
| Ingresso | lineare o non lineare, Lab, display-referred |
| Elaborazione | non lineare, Lab |
| Uscita | non lineare, Lab, display-referred |

I dati sono quelli della scheda tecnica del manuale[^manuale-monochrome] e coincidono con `description()` nel sorgente.[^src-monochrome] Il sorgente lo colloca nei gruppi *colore* ed *effetti* e ne dichiara il supporto al blending.[^src-monochrome]

## Quando usarlo nel flusso scene-referred

Il modulo lavora in Lab e in ambito display-referred: non è un modulo scene-referred. Per questo motivo:

- è adatto a una conversione rapida, anche come punto di partenza creativo;
- per un b/n curato, il manuale indirizza ai preset di film emulation di **color calibration**;[^manuale-monochrome]
- se compaiono pixel neri anomali, in particolare con sorgenti luminose blu molto sature nell'inquadratura, il manuale suggerisce di attivare l'opzione *gamut clipping* del modulo **input color profile**.[^manuale-monochrome]

## Controlli

- **Posizione e dimensione del filtro**: il filtro è mostrato in un grafico sul piano cromatico. Nella posizione centrale di default l'effetto è neutro; trascinandolo altrove si applica un filtro analogo a un filtro colorato davanti all'obiettivo. La rotella del mouse sul grafico cambia la dimensione del filtro: un filtro più piccolo è più selettivo sulle tonalità.[^manuale-monochrome][^src-monochrome]
- **Selettore colore (picker)**: imposta automaticamente posizione e dimensione del filtro sulla base di un'area selezionata nell'immagine.[^manuale-monochrome]
- **highlights**: controlla quanto mantenere le alte luci.[^manuale-monochrome]

Procedura suggerita dal manuale: ridurre prima la dimensione del filtro per concentrarne l'effetto, spostarlo sulla tavolozza delle tonalità per trovare la resa desiderata, poi allargarlo gradualmente per includere più tonalità e ottenere una tonalità più naturale.[^manuale-monochrome]

## Parametri

| Parametro | Intervallo | Default | Note |
|---|---|---|---|
| `a` (posizione del filtro, asse a di Lab) | non dichiarato | 0,0 | Modificabile solo trascinando nel grafico, non ha cursore.[^src-monochrome] |
| `b` (posizione del filtro, asse b di Lab) | non dichiarato | 0,0 | Come sopra.[^src-monochrome] |
| `size` (dimensione del filtro) | non dichiarato | 2,0 | Modificabile con la rotella sul grafico.[^src-monochrome] |
| **highlights** | 0,00 – 1,00 | 0,00 | Cursore senza fattore di scala o suffisso di visualizzazione.[^src-monochrome] |

### Preset

Il modulo fornisce un solo preset, **red filter**, con `size` 2,3, `a` 32,0, `b` 64,0 e `highlights` 0,0.[^src-monochrome]

## Note d'uso

- Il modulo supporta il blending, quindi la conversione si può limitare a una zona con una maschera.[^src-monochrome]
- Per un controllo più fine della resa tonale in b/n, parti dai preset di **color calibration** invece di affinare a lungo questo modulo.[^manuale-monochrome]

## Fonti

[^manuale-monochrome]: Manuale utente darktable 5.6, sezione *processing modules*, modulo monochrome.
[^src-monochrome]: Sorgente darktable, tag `release-5.6.2`, `src/iop/monochrome.c`: struct dei parametri, `description()`, `init_presets()`, `gui_init()`.
