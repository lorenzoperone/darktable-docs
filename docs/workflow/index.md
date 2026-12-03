# Flusso di lavoro

Dall'importazione all'esportazione: ogni passo nel giusto ordine.

!!! tip "Il 90% delle foto"
    La maggior parte delle immagini richiede solo i passaggi 3-7. Le correzioni tecniche si automatizzano con i preset, le maschere si usano solo per regolazioni mirate, e la finitura è opzionale.

## Sequenza raccomandata

| Fase | Operazione | Modulo | Dettaglio |
|------|-----------|--------|-----------|
| 1 | [Importazione e organizzazione](import.md) | Lighttable | Organizzazione, stelle, etichette |
| 2 | [Correzioni tecniche](../modules/lens-correction.md) | Lens Correction, Demosaic, Denoise | Auto-preset consigliati |
| 3 | [Esposizione](exposure.md) | Exposure | Posizionare il grigio medio |
| 4 | [Gestione colore](color.md) | Color Calibration | Tab CAT, adattamento cromatico |
| 5 | [Tone mapping](tone.md) | AgX / Sigmoid / Filmic | Uno solo alla volta |
| 6 | [Scultura della luce](../modules/tone-equalizer.md) | Tone Equalizer | Interazione mouse sull'immagine |
| 7 | [Color grading](../modules/color-balance-rgb.md) | Color Balance RGB | Vibrance + look creativo |
| 8 | [Maschere (se necessario)](../masking/index.md) | Drawn / Parametric / AI | Solo per regolazioni mirate |
| 9 | [Finitura](../modules/diffuse-sharpen.md) | Diffuse or Sharpen | Con parsimonia |
| 10 | [Esportazione](export.md) | Export | sRGB per web, AdobeRGB per stampa |

<svg class="pipe" viewBox="0 0 900 246" role="img" aria-label="RAW → Correzioni tecniche (esposizione, bilanciamento, calibrazione colore) → Tone mapping (AgX / Sigmoid / Filmic) → Color grading e maschere (Tone EQ, CB RGB, finitura) → Esporta"><defs><marker id="pa-index1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="144.0" y="67.4" text-anchor="middle">RAW</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">Correzioni tecniche</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">(esposizione, bilanciamento,</text><text class="pipe-m" x="450.0" y="87.4" text-anchor="middle">calibrazione colore)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="106" rx="10"/><text class="pipe-t" x="756.0" y="57.4" text-anchor="middle">Tone mapping</text><text class="pipe-m" x="756.0" y="77.4" text-anchor="middle">(AgX / Sigmoid / Filmic)</text><rect class="pipe-box" x="163.0" y="150" width="268.0" height="86" rx="10"/><text class="pipe-t" x="297.0" y="187.4" text-anchor="middle">Color grading e maschere</text><text class="pipe-m" x="297.0" y="207.4" text-anchor="middle">(Tone EQ, CB RGB, finitura)</text><rect class="pipe-box" x="469.0" y="150" width="268.0" height="86" rx="10"/><text class="pipe-t" x="603.0" y="197.4" text-anchor="middle">Esporta</text><path class="pipe-arr" d="M278.0 63.0H314.0" marker-end="url(#pa-index1)"/><path class="pipe-arr" d="M584.0 63.0H620.0" marker-end="url(#pa-index1)"/><path class="pipe-arr" d="M756.0 116.0V133.0H297.0V148.0" marker-end="url(#pa-index1)"/><path class="pipe-arr" d="M431.0 193.0H467.0" marker-end="url(#pa-index1)"/></svg>

## 10 principi universali

Dall'analisi di 12 video-tutorial di *A Dabble in Photography*:

1. **Attivare sempre il capture sharpening** all'inizio nel modulo Demosaic[^pipeline]
2. **Impostare i punti nero/bianco** all'inizio del workflow AgX[^agx]
3. **Usare il bordo bianco** (`Cmd+B`) per valutare l'esposizione[^firststeps]
4. **Duplicare i moduli** per separare creazione maschera e regolazioni[^landscape]
5. **Creare le maschere in cima alla pipeline** per massima compatibilita'[^dt54]
6. **Monitorare le modalita' di fusione** -- Multiply clippa le alte luci; preferire Overlay[^dragan]
7. **Usare feathering/opacita'** invece di modifiche drastiche ai parametri[^nightsky]
8. **Vettorizzare le maschere raster esterne** per risparmiare spazio[^aimasks]
9. **Sfruttare il sistema snapshot** per confronti prima/dopo[^dt52]
10. **Salvare stili/preset** per consistenza nel batch editing[^pipeline]

## Fonti

[^firststeps]: *[darktable first steps ep01](https://www.youtube.com/watch?v=P4cL61ZHqFw)* -- A Dabble in Photography
[^pipeline]: *[The darktable pipeline for beginners](https://www.youtube.com/watch?v=1nPW6WPhhTo)* -- A Dabble in Photography
[^agx]: *[A guide to AGX in darktable](https://www.youtube.com/watch?v=iaZ2-QvOHyA)* -- A Dabble in Photography
[^dt54]: *[darktable 5.4 NEW UPDATE](https://www.youtube.com/watch?v=yiTqUgoWg6Q)* -- A Dabble in Photography
[^dt52]: *[New Release: darktable 5.2](https://www.youtube.com/watch?v=YcLJMaDbfRA)* -- A Dabble in Photography
[^dragan]: *[The Dragan effect in darktable](https://www.youtube.com/watch?v=EuvG0lh8OB8)* -- A Dabble in Photography
[^nightsky]: *[darktable Night Sky Full Edit](https://www.youtube.com/watch?v=5P0Yj_vqy5w)* -- A Dabble in Photography
[^landscape]: *[Darktable landscape edit with AI](https://www.youtube.com/watch?v=OERXOFz9lEo)* -- A Dabble in Photography
[^aimasks]: *[AI masks in darktable](https://www.youtube.com/watch?v=7yd5riDmUjk)* -- A Dabble in Photography
