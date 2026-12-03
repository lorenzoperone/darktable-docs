# Il pixelpipe

In darktable non esistono "livelli" come in Photoshop né uno storico di azioni distruttive come in molti editor. Ogni modifica è un **modulo** che elabora i pixel in un ordine fisso e prevedibile: il **pixelpipe** (o *pixel pipeline*). Capire come funziona è il salto concettuale più importante per chi arriva da Lightroom — perché spiega *perché* le regolazioni vanno messe in un certo ordine e *perché* due moduli apparentemente simili danno risultati diversi a seconda di dove agiscono.

!!! info "L'idea in una riga"
    darktable non "applica filtri sull'immagine visualizzata": costruisce una **catena di elaborazione** che parte dai dati grezzi del sensore (scene-referred, lineari rispetto alla luce) e arriva all'immagine finale (display-referred). L'ordine dei moduli nella catena conta.

<svg class="pipe" viewBox="0 0 900 226" role="img" aria-label="Fase lineare (scene-referred) RAW → demosaicizzazione → riduzione rumore → esposizione → equalizzatore toni → calibrazione colore → bilanciamento colore → Tone mapping — scegli uno — AgX · Filmic RGB "><defs><marker id="pa-index1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="191.5" height="206" rx="10"/><text class="pipe-t" x="105.8" y="47.4" text-anchor="middle">Fase lineare</text><text class="pipe-m" x="105.8" y="67.4" text-anchor="middle">(scene-referred)</text><text class="pipe-m" x="105.8" y="87.4" text-anchor="middle">RAW → demosaicizzazion</text><text class="pipe-m" x="105.8" y="107.4" text-anchor="middle">e → riduzione rumore</text><text class="pipe-m" x="105.8" y="127.4" text-anchor="middle">→ esposizione →</text><text class="pipe-m" x="105.8" y="147.4" text-anchor="middle">equalizzatore toni</text><text class="pipe-m" x="105.8" y="167.4" text-anchor="middle">→ calibrazione colore</text><text class="pipe-m" x="105.8" y="187.4" text-anchor="middle">→ bilanciamento colore</text><rect class="pipe-box pipe-accent" x="239.5" y="10" width="191.5" height="206" rx="10"/><text class="pipe-t" x="335.2" y="87.4" text-anchor="middle">Tone mapping</text><text class="pipe-m" x="335.2" y="107.4" text-anchor="middle">— scegli uno —</text><text class="pipe-m" x="335.2" y="127.4" text-anchor="middle">AgX · Filmic RGB ·</text><text class="pipe-m" x="335.2" y="147.4" text-anchor="middle">Sigmoideo</text><rect class="pipe-box" x="469.0" y="10" width="191.5" height="206" rx="10"/><text class="pipe-t" x="564.8" y="87.4" text-anchor="middle">Fase display</text><text class="pipe-m" x="564.8" y="107.4" text-anchor="middle">(display-referred)</text><text class="pipe-m" x="564.8" y="127.4" text-anchor="middle">contrasto locale ·</text><text class="pipe-m" x="564.8" y="147.4" text-anchor="middle">finitura</text><rect class="pipe-box" x="698.5" y="10" width="191.5" height="206" rx="10"/><text class="pipe-t" x="794.2" y="117.4" text-anchor="middle">Esporta</text><path class="pipe-arr" d="M201.5 113.0H237.5" marker-end="url(#pa-index1)"/><path class="pipe-arr" d="M431.0 113.0H467.0" marker-end="url(#pa-index1)"/><path class="pipe-arr" d="M660.5 113.0H696.5" marker-end="url(#pa-index1)"/></svg>

## Perché l'ordine conta

I moduli **non** vengono applicati nell'ordine in cui li attivi, ma in un **ordine interno fisso** (il *module order*), pensato perché ogni operazione lavori sui dati nello stato più adatto. Per esempio: la riduzione del rumore agisce presto, sui dati lineari del sensore; il tone mapping (*filmic rgb*, *sigmoid*, *agx*) comprime la gamma dinamica più a valle; il color grading creativo arriva ancora dopo.

Questo è anche il motivo per cui la guida raccomanda una [sequenza di lavoro](../workflow/index.md) precisa: non è una preferenza stilistica, ma l'allineamento col modo in cui il pixelpipe tratta i dati.

## Le pagine di questa sezione

- **[Il pixelpipe e l'ordine dei moduli](module-order.md)** — come è strutturata la catena, i preset di ordine versionati (*v5.0*, *v3.0*) e quando cambiarli.
- **[Anatomia di un modulo](anatomia-modulo.md)** — header, controlli, attivazione, e cosa significano le icone di ogni modulo.
- **[Cronologia (history stack)](history-stack.md)** — come darktable registra ogni modifica in modo non distruttivo, la compressione della cronologia e undo/redo.
- **[Preset e istanze multiple](preset-istanze.md)** — salvare configurazioni riutilizzabili e applicare lo stesso modulo più volte con maschere diverse.

!!! tip "Non distruttivo per design"
    Tutte le modifiche sono parametri salvati in un file collaterale `.xmp` accanto al RAW: l'originale non viene mai toccato. Puoi tornare indietro su qualsiasi passo in qualsiasi momento — vedi [cronologia](history-stack.md).
