# Prepara darktable: il pacchetto Lorenzo easy

La prima volta che si apre la camera oscura, darktable mostra decine di moduli. Per il flusso di questa guida ne servono pochi. **Lorenzo easy** è un pacchetto di configurazione che riduce l'interfaccia ai moduli che contano e assegna a ciascuno un tasto, in modo da regolarli tenendo premuto il tasto e muovendo il mouse.

È un adattamento di **DT Pro** di [darktable.info](https://darktable.info/en/), una guida online che segue lo stesso approccio, rivisto per la tastiera italiana e verificato su darktable {{ dt_version }}.

[:material-download: Scarica il pacchetto (zip)](../esercizi/kit/lorenzo-easy.zip){ .md-button .md-button--primary download }
[:material-file-pdf-box: Mappa delle scorciatoie (PDF, A4)](../esercizi/kit/lorenzo-easy-mappa.pdf){ .md-button download }

## Cosa contiene

Tre parti indipendenti: puoi installarne una sola o tutte.

| Parte | File | Cosa fa |
|---|---|---|
| Gruppi di moduli | `Lorenzo easy.dtpreset` | Due schede, *Basics* e *Details*, con i soli moduli del flusso, più il pannello di accesso rapido con i controlli di AgX |
| Scorciatoie | `shortcutsrc-lorenzo-easy.txt` | Un tasto per ogni modulo principale della camera oscura; le altre scorciatoie restano quelle di darktable |
| Tema | cartella `themes` | Tema scuro che mostra sull'intestazione di ogni modulo la lettera della sua scorciatoia |

Lo zip contiene anche la mappa in PDF, le istruzioni (`LEGGIMI.txt`) e le licenze.

## Installazione

I nomi di menu e pulsanti sono quelli dell'interfaccia inglese di darktable.

1. **Tema.** Copia il contenuto della cartella `themes` nella cartella dei temi di darktable: `~/.config/darktable/themes/` su macOS e Linux, `%LOCALAPPDATA%\darktable\themes\` su Windows. Poi apri *preferences* (l'ingranaggio), scheda *general*, e scegli il tema **Lorenzo-easy**.
2. **Gruppi di moduli.** In *preferences*, scheda *presets*, premi *import* e scegli `Lorenzo easy.dtpreset`. In camera oscura, dal menu dei gruppi di moduli in alto nel pannello destro, scegli **Lorenzo easy**.
3. **Scorciatoie.** In *preferences*, scheda *shortcuts*, premi *import…* e scegli `shortcutsrc-lorenzo-easy.txt`. Cambiano solo i tasti presenti nel file.

!!! tip "Se avevi già DT Pro"
    Con le scorciatoie DT Pro di darktable.info già importate, retouch resta anche sul tasto Y. Nella scheda *shortcuts* cerca «retouch» e cancella la scorciatoia su Y.

Per tornare indietro: nella scheda *shortcuts* il pulsante *restore…* ripristina le scorciatoie predefinite o quelle di inizio sessione; il tema si cambia dalla scheda *general*.

## La mappa delle scorciatoie

![Mappa delle scorciatoie Lorenzo easy: tastiera italiana con i tasti dei moduli colorati per fila, istruzioni d'uso e azioni del mouse per ogni modulo](../images/lorenzo-easy/mappa-scorciatoie.png)

Il principio è uno solo: **tieni premuto il tasto di un modulo e usa il mouse**. Premuto e rilasciato, il tasto apre il modulo; con il clic sinistro lo riporta ai valori predefiniti; con il movimento del mouse o la rotella regola il cursore indicato nella mappa, senza doverlo cercare nel pannello. Le file della tastiera raggruppano i moduli per funzione, con lo stesso colore usato dalle lettere del tema.

## I moduli nei gruppi

I gruppi seguono la struttura di darktable.info: *Basics* per lo sviluppo di ogni foto, *Details* per correzioni e rifiniture.

**Basics:** [AgX](../modules/agx.md), [demosaic](../modules/demosaicing.md) (per il *capture sharpening*), [raw chromatic aberrations e chromatic aberrations](../modules/chromatic-aberrations.md), [color balance rgb](../modules/color-balance-rgb.md), [color calibration](../modules/color-calibration.md), [crop](../modules/crop-rotate.md), [exposure](../modules/exposure.md), [rotate and perspective](../modules/rotate-perspective.md), [tone equalizer](../modules/tone-equalizer.md), [white balance](../modules/white-balance.md).

**Details:** [color equalizer](../modules/color-equalizer.md), [denoise (profiled)](../modules/denoise.md), [diffuse or sharpen](../modules/diffuse-sharpen.md), [grain](../modules/grain.md), [highlight reconstruction](../modules/highlight-reconstruction.md), [lens correction](../modules/lens-correction.md), [retouch](../modules/retouch.md), [vignetting](../modules/vignetting.md), [watermark](../modules/watermark.md), [contrast equalizer](../modules/contrast-equalizer.md).

## Differenze rispetto a DT Pro

- **Retouch su Z** invece che su Y: sulla tastiera italiana Z sta nella fila in basso, con X C V B.
- **S, E e T allineati alla scheda stampabile di DT Pro**: S su/giù regola *gamut compression*; E regola tinta e croma globali di color balance rgb (scheda *4 ways*); T + clic riporta ai valori predefiniti raw chromatic aberrations, il modulo che T apre.
- **Tolti** *black level correction* su F e i gesti su G, che ora cambia solo vista.
- **Tema** basato sul foglio di stile di darktable {{ dt_version }}.

## Licenza

Gruppi di moduli, scorciatoie e mappa sono adattati da DT Pro di [darktable.info](https://darktable.info/en/) e distribuiti, come l'originale, con licenza [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.it). Il tema deriva da DT-Pro-dark-SC di darktable.info e dal tema di darktable, ed è distribuito con licenza [GNU GPL v3](https://www.gnu.org/licenses/gpl-3.0.html).
