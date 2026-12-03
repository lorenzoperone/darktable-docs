# Da Lightroom a darktable

Questo workshop accompagna chi arriva da Lightroom nel flusso di sviluppo di una foto RAW in **darktable {{ dt_version }}**. Non si tratta di «fare come Lightroom»: darktable lavora con un'architettura diversa (**scene-referred, non distruttiva, modulare**), e il modo più rapido per orientarsi è sapere quale modulo corrisponde a quale pannello e dove le due logiche divergono.[^darktable-not-lightroom]

!!! info "Nessun mapping 1:1"
    darktable non è un «Lightroom open source». Elabora i dati in RGB lineare con un'ordine fisso dei moduli (la *pixelpipe*), mentre in Lightroom si lavora per pannelli. Per questo esistono equivalenze funzionali, non corrispondenze esatte tra cursori.[^darktable-not-lightroom]

!!! note "Valori nelle schede dei moduli"
    Questa pagina non prescrive valori «tipici»: dipendono dalla foto. Intervalli e default verificati di ogni modulo sono nelle rispettive schede, collegate sotto.

## Mappa: dal pannello di Lightroom al modulo di darktable

| In Lightroom | In darktable | Scheda |
|---|---|---|
| Basic › Exposure | `exposure` | [exposure](../modules/exposure.md) |
| Basic › Temp / Tint | `white balance` (parte tecnica) e `color calibration` (adattamento cromatico) | [white balance](../modules/white-balance.md) · [color calibration](../modules/color-calibration.md) |
| Basic › Highlights / Shadows / Whites / Blacks | `tone equalizer` e un tone mapper (`agx`, `sigmoid` o `filmic rgb`) | [tone equalizer](../modules/tone-equalizer.md) · [agx](../modules/agx.md) · [sigmoid](../modules/sigmoid.md) · [filmic rgb](../modules/filmic-rgb.md) |
| Basic › Vibrance / Saturation, HSL | `color balance rgb`, `color calibration` | [color balance rgb](../modules/color-balance-rgb.md) |
| Tone Curve | `tone curve` (display-referred), `rgb curve` | [tone curve](../modules/tone-curve.md) · [rgb curve](../modules/rgb-curve.md) |
| Texture / Clarity | `local contrast`, `contrast equalizer`, `diffuse or sharpen` | [local contrast](../modules/local-contrast.md) · [contrast equalizer](../modules/contrast-equalizer.md) · [diffuse or sharpen](../modules/diffuse-sharpen.md) |
| Detail › Noise Reduction | `denoise (profiled)` | [denoise](../modules/denoise.md) |
| Detail › Sharpening | `diffuse or sharpen` (consigliato), capture sharpen in `demosaic` | [diffuse or sharpen](../modules/diffuse-sharpen.md) · [demosaic](../modules/demosaicing.md) |
| Lens Corrections | `lens correction` | [lens correction](../modules/lens-correction.md) |
| Transform / Crop | `rotate and perspective`, `crop` | [rotate and perspective](../modules/rotate-perspective.md) · [crop](../modules/crop-rotate.md) |
| Effects › Vignetting | `vignetting` (effetto creativo) | [vignetting](../modules/vignetting.md) |
| Split Toning / Color Grading | `color balance rgb` | [color balance rgb](../modules/color-balance-rgb.md) |

Le corrispondenze sono indicative: consulta sempre la scheda del modulo per i controlli reali.

## L'ordine non lo decidi tu

In Lightroom l'ordine in cui usi i pannelli non cambia il risultato; in darktable i moduli agiscono in una sequenza fissa (*module order*) che non dipende dall'ordine in cui li attivi. Per esempio, `denoise (profiled)` agisce presto, sui dati lineari del sensore, e il tone mapper più avanti.[^pipeline-order] La guida segue questo ordine: vedi [il pixelpipe e l'ordine dei moduli](../pipeline/module-order.md).

## Passo 1: apri l'immagine e non toccare nulla

Seleziona la foto nella *lighttable* e premi `D` per entrare nella *darkroom*. Con il flusso *scene-referred* darktable applica già dei moduli di partenza (profilo colore di ingresso, bilanciamento del bianco, un'esposizione di base e il tone mapper scelto nelle preferenze) e **non** una curva base come in Lightroom.[^wb-manual] Valuta l'immagine così com'è prima di intervenire; se vuoi ripartire, usa la cronologia (*history stack*).

## Passo 2: esposizione

Modulo [`exposure`](../modules/exposure.md). L'esposizione si corregge qui, in EV, prima del tone mapper. Per controllare se le luci sono clippate nel file RAW usa il *raw overexposed warning* (`Shift`+`O`).

## Passo 3: bilanciamento del bianco e colore

Il modulo `white balance` ha un compito tecnico: i valori di partenza derivano dal bilanciamento del bianco memorizzato nei dati Exif. Non è pensato come modulo creativo.[^wb-manual] Il manuale indica [`color calibration`](../modules/color-calibration.md) come metodo più moderno e flessibile per controllare il bilanciamento del bianco; alcune impostazioni di base restano comunque necessarie in `white balance` perché il demosaicing funzioni.[^wb-manual]

!!! warning "Niente profili DCP"
    darktable non legge i profili DCP di Lightroom: i colori di partenza derivano dalle matrici integrate per ogni fotocamera o da un profilo ICC in *input color profile*; gli affinamenti si fanno con `color calibration`.[^darktable-not-lightroom]

## Passo 4: toni (luci e ombre)

Il «Highlights/Shadows» di Lightroom si traduce con il [`tone equalizer`](../modules/tone-equalizer.md) e, per la compressione della gamma dinamica, con uno dei tone mapper: [AgX](../modules/agx.md), [sigmoid](../modules/sigmoid.md) o [filmic rgb](../modules/filmic-rgb.md). Ne usi uno solo per immagine.

`filmic rgb` non è una versione «più potente» di `tone curve`: sono moduli per fasi diverse. `tone curve` e `base curve` sono display-referred; un tone mapper trasforma i dati scene-referred in dati per la visualizzazione. Dopo il tone mapper contrasto e colore si rifiniscono con moduli come `color balance rgb`.[^dt-workflow]

## Passo 5: dettaglio e rumore

- **Rumore**: [`denoise (profiled)`](../modules/denoise.md) usa profili di rumore per sensore e ISO. Il manuale non raccomanda più due istanze (una per luma, una per chroma) con i metodi di fusione colore.[^denoise-manual]
- **Nitidezza**: il modulo `sharpen` (maschera di contrasto) lavora in Lab ed è sconsigliato dal manuale; per la nitidezza usa `diffuse or sharpen` o il *capture sharpening* nel `demosaic`.[^sharpen-manual]

## Passo 6: correzioni ottiche e geometriche

- [`lens correction`](../modules/lens-correction.md): nella maggior parte dei casi basta attivarlo; darktable riconosce l'obiettivo e applica automaticamente le correzioni disponibili.[^lens-manual] La vignettatura ottica si corregge qui; il modulo [`vignetting`](../modules/vignetting.md) serve invece a scopo creativo.
- [`rotate and perspective`](../modules/rotate-perspective.md): per orizzonti inclinati e linee cadenti.[^rotate-manual]

## Passo 7: colore creativo

In Lightroom i viraggi si fanno con Split Toning / Color Grading; in darktable il modulo di riferimento è [`color balance rgb`](../modules/color-balance-rgb.md) (scheda *4 ways*). Il modulo ha preset integrati con il prefisso «basic colorfulness» (standard, natural skin, vibrant colors, legacy)[^cbrgb-presets]: non ci sono preset di teal/orange o di emulazione pellicola, che si costruiscono a mano.

## Migrare da Lightroom: cosa si porta dietro

- **File XMP.** All'importazione darktable cerca i file `<nome>.xmp` di Lightroom: li legge ma non li modifica. Dai file di Lightroom importa tag (anche gerarchici), etichette colore, valutazioni e informazioni GPS. Non devi aspettarti di ritrovare la modifica: il manuale dice esplicitamente che l'obiettivo non è sostituire un altro programma, ma recuperare parte del lavoro già fatto.[^sidecar-manual]
- **Preset.** I preset di Lightroom non sono importabili; darktable usa gli *stili*, file `.dtstyle` che si possono esportare e condividere.[^styles-manual]
- **Catalogo.** darktable usa un database di libreria più un file XMP *sidecar* accanto a ogni immagine, non metadati incorporati nel RAW.[^sidecar-manual]
- **Valutazione del colore.** La modalità *color assessment* (`Ctrl`+`B`) mostra l'immagine come prevede ISO 12646, per valutare i toni senza farsi ingannare dal contesto.[^color-assessment]

## Domande frequenti

**L'immagine sembra piatta dopo aver abilitato un tone mapper.** Il tone mapper porta i dati scene-referred su un intervallo di visualizzazione; contrasto e colore si rifiniscono poi, per esempio con [`color balance rgb`](../modules/color-balance-rgb.md) o `tone equalizer`.

**`base curve` o `tone curve` con il flusso scene-referred?** `base curve` è un modulo display-referred, pensato per il flusso precedente; nel flusso scene-referred si usa un tone mapper. Le [schede dei moduli](../modules/index.md) indicano i limiti di ciascuno.

**Il rumore aumenta dopo la nitidezza.** La nitidezza amplifica il rumore esistente. Riduci l'effetto o aumenta la riduzione del rumore, che agisce comunque prima nella pixelpipe.

## Risorse

- [darktable.fr — De Lightroom à darktable](https://darktable.fr/posts/2018/02/de-lightroom-a-darktable-01-importation-et-tri/) (serie in francese, 5 parti)[^de-lightroom-a-darktable-01]
- [darktable.fr — Faire comme Lightroom mais avec darktable](https://darktable.fr/posts/2017/07/faire-comme-lightroom-mais-avec-darktable/)[^faire-comme-lightroom]
- [Manuale utente darktable](https://docs.darktable.org/usermanual/development/en/)
- [darktable.info — Scene-referred workflow](https://darktable.info/en/darktable-first-steps/understand/scene-referred-workflow/)[^darktable-info-scene-referred]

Le serie francesi risalgono a versioni precedenti di darktable: usale per capire la logica del passaggio, non per le procedure puntuali.

## Fonti

[^darktable-not-lightroom]: darktable.fr, ["darktable n'est pas le clone gratuit de Lightroom"](https://darktable.fr/posts/2020/01/darktable-nest-pas-le-clone-gratuit-de-lightroom/)
[^pipeline-order]: Manuale utente darktable 5.6, *denoise (profiled)*: il modulo è prima di *input color profile* nella pixelpipe; vedi [il pixelpipe e l'ordine dei moduli](../pipeline/module-order.md).
[^wb-manual]: Manuale utente darktable 5.6, *Module reference → processing modules → white balance* (§ 8.2.74): [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/white-balance/)
[^dt-workflow]: Manuale utente darktable 5.6, *An introduction to darktable's workflow* (§ 1.4, *tone mapping*).
[^denoise-manual]: Manuale utente darktable 5.6, *denoise (profiled)* (§ 8.2.25): [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/denoise-profiled/)
[^sharpen-manual]: Manuale utente darktable 5.6, *sharpen* (processing modules): [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/sharpen/)
[^lens-manual]: Manuale utente darktable 5.6, *lens correction* (§ 8.2.40): [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/lens-correction/)
[^rotate-manual]: Manuale utente darktable 5.6, *rotate and perspective*: [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/rotate-perspective/)
[^cbrgb-presets]: Manuale utente darktable 5.6, *color balance rgb*, sezione preset: [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-balance-rgb/)
[^sidecar-manual]: Manuale utente darktable 5.6, *Sidecar files & non-destructive editing* (§ 1.3, in particolare § 1.3.2 *importing sidecar files generated by other applications*).
[^styles-manual]: Manuale utente darktable 5.6, *styles* (importazione ed esportazione di file `.dtstyle`).
[^color-assessment]: Manuale utente darktable 5.6, *color assessment* (modalità ISO 12646, scorciatoia `Ctrl`+`B`).
[^de-lightroom-a-darktable-01]: darktable.fr, ["De Lightroom à darktable 01 – Importation et tri"](https://darktable.fr/posts/2018/02/de-lightroom-a-darktable-01-importation-et-tri/)
[^faire-comme-lightroom]: darktable.fr, ["Faire comme Lightroom mais avec darktable"](https://darktable.fr/posts/2017/07/faire-comme-lightroom-mais-avec-darktable/)
[^darktable-info-scene-referred]: darktable.info, ["Scene-Referred Workflow"](https://darktable.info/en/darktable-first-steps/understand/scene-referred-workflow/)
