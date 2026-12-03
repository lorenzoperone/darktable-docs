# Workshop: casi pratici di editing

Esercitazioni passo-passo basate su video-tutorial reali e articoli della community. Ogni caso mostra il **perche'** dietro ogni scelta, non solo il **come**.

!!! tip "Come usare queste guide"
    Ogni pagina e' un case study completo: parte dall'immagine RAW non elaborata e arriva al risultato finale. Segui i passi nell'ordine, ma adatta i valori alla tua immagine -- i numeri indicati sono punti di partenza, non regole assolute.

## Casi disponibili

| Caso | Genere | Tone mapper | Difficolta' |
|------|--------|-------------|-------------|
| [Bianco e Nero](black-white.md) | IR / Monocromatico | Filmic RGB | Intermedia |
| [Ritratto](portrait.md) | Chiaroscuro / Dragan | AgX / Tone Curve | Intermedia |
| [Paesaggio](landscape.md) | Tramonto con albero | Sigmoid | Avanzata |
| [Scarsa illuminazione](lowlight.md) | Concerto / Notturno | AgX | Intermedia |

## Cosa impari in ogni caso

=== "Bianco e Nero"
    Conversione monocromatica da foto infrarosso, scambio canali RGB, maschere parametriche basate su crominanza, viraggio con Color Balance RGB.

=== "Ritratto"
    Effetto Dragan (alto contrasto), modalita' di fusione, ritocco selettivo dei colori della pelle, contrasto locale, vignettatura creativa.

=== "Paesaggio"
    Maschere combinate (disegnata + parametrica), riutilizzo delle maschere raster, effetto luce solare, gestione della foschia, calibrazione avanzata.

=== "Scarsa illuminazione"
    Esposizione aggressiva su ISO alti, AGX per controllo tonale, Color Equalizer per brillanza, gestione del rumore senza perdere dettaglio.

## Principi trasversali

Dall'analisi dei video-tutorial di *A Dabble in Photography* e degli articoli pixls.us:

1. **L'ordine conta** -- le maschere vanno create in cima alla pipeline per massima compatibilita'
2. **Duplicare i moduli** -- separa creazione maschera e regolazioni in istanze diverse
3. **Monitorare le modalita' di fusione** -- Multiply clippa le alte luci; Overlay e' piu' sicuro
4. **Usare feathering/opacita'** -- evita modifiche drastiche ai parametri
5. **Sfruttare gli snapshot** -- confronti prima/dopo ad ogni passaggio chiave

## Struttura di ogni caso

Ogni pagina segue questa struttura:

<svg class="pipe" viewBox="0 0 900 186" role="img" aria-label="Contesto → Analisi RAW → Correzioni tecniche → Tone mapping → Maschere → Color grading → Finitura → Riepilogo"><defs><marker id="pa-index1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="191.5" height="66" rx="10"/><text class="pipe-t" x="105.8" y="47.4" text-anchor="middle">Contesto</text><rect class="pipe-box" x="239.5" y="10" width="191.5" height="66" rx="10"/><text class="pipe-t" x="335.2" y="47.4" text-anchor="middle">Analisi RAW</text><rect class="pipe-box" x="469.0" y="10" width="191.5" height="66" rx="10"/><text class="pipe-t" x="564.8" y="47.4" text-anchor="middle">Correzioni tecniche</text><rect class="pipe-box" x="698.5" y="10" width="191.5" height="66" rx="10"/><text class="pipe-t" x="794.2" y="47.4" text-anchor="middle">Tone mapping</text><rect class="pipe-box" x="10.0" y="110" width="191.5" height="66" rx="10"/><text class="pipe-t" x="105.8" y="147.4" text-anchor="middle">Maschere</text><rect class="pipe-box" x="239.5" y="110" width="191.5" height="66" rx="10"/><text class="pipe-t" x="335.2" y="147.4" text-anchor="middle">Color grading</text><rect class="pipe-box" x="469.0" y="110" width="191.5" height="66" rx="10"/><text class="pipe-t" x="564.8" y="147.4" text-anchor="middle">Finitura</text><rect class="pipe-box" x="698.5" y="110" width="191.5" height="66" rx="10"/><text class="pipe-t" x="794.2" y="147.4" text-anchor="middle">Riepilogo</text><path class="pipe-arr" d="M201.5 43.0H237.5" marker-end="url(#pa-index1)"/><path class="pipe-arr" d="M431.0 43.0H467.0" marker-end="url(#pa-index1)"/><path class="pipe-arr" d="M660.5 43.0H696.5" marker-end="url(#pa-index1)"/><path class="pipe-arr" d="M794.2 76.0V93.0H105.8V108.0" marker-end="url(#pa-index1)"/><path class="pipe-arr" d="M201.5 143.0H237.5" marker-end="url(#pa-index1)"/><path class="pipe-arr" d="M431.0 143.0H467.0" marker-end="url(#pa-index1)"/><path class="pipe-arr" d="M660.5 143.0H696.5" marker-end="url(#pa-index1)"/></svg>

Le tabelle **Riepilogo impostazioni** a fine pagina riassumono tutti i moduli e i parametri usati, per riferimento rapido.
