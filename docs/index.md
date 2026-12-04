# Guida al post-processing con darktable

Benvenuto nella guida operativa al flusso di lavoro **scene-referred** in darktable.

!!! tip "Da dove iniziare"
    Se sei all'inizio segui il **[percorso di apprendimento](percorso.md)**: tre livelli, con le pagine nell'ordine giusto. Per vedere subito il metodo all'opera c'è la **[lezione interattiva](workflow/lezione-interattiva.md)**; per metterti alla prova, gli **[esercizi con RAW](esercizi/index.md)** scaricabili.

!!! info "Obiettivo"
    Questa guida non e' un manuale del software. Non troverai qui la lista di ogni parametro.
    Il suo scopo e' accompagnarti dall'apertura del programma all'esportazione finale,
    con un ordine logico, esempi concreti e le ragioni dietro ogni scelta.

Guida basata su darktable **{{ dt_version }}** (sorgenti {{ dt_source_tag }}) · ultimo aggiornamento: **{{ guide_updated }}**.

## Cosa trovi qui

<div class="grid cards" markdown>

- :material-school: **Percorso ed esercizi**

    Tre livelli di apprendimento, una lezione interattiva e RAW da scaricare per esercitarti.

    [:octicons-arrow-right-24: Il percorso](percorso.md) · [Esercizi](esercizi/index.md)

- :material-camera-enhance: **Flusso di lavoro**

    Dall'importazione all'esportazione: ogni passo nel giusto ordine.

    [:octicons-arrow-right-24: Inizia dal flusso](workflow/index.md)

- :material-tune: **Moduli darktable**

    Exposure, Filmic RGB, Color Calibration, Tone Equalizer e gli altri moduli chiave.

    [:octicons-arrow-right-24: Esplora i moduli](modules/index.md)

- :material-palette: **Teoria del colore**

    Scene-referred, bilanciamento del bianco, profili ICC.

    [:octicons-arrow-right-24: Teoria del colore](color/index.md)

- :material-selection-ellipse: **Maschere**

    Disegnate, parametriche, raster, AI -- editing selettivo e di precisione.

    [:octicons-arrow-right-24: Maschere](masking/index.md)

- :material-export: **Esportazione**

    Formati, stili, preset e batch editing.

    [:octicons-arrow-right-24: Esportazione](export/index.md)

- :material-book-open-variant: **Appendice**

    Glossario, shortcut e risorse esterne.

    [:octicons-arrow-right-24: Appendice](appendix/resources.md)

</div>

## Paradigma scene-referred

La post-produzione moderna in darktable si basa sul paradigma **scene-referred**:
i dati del sensore vengono mantenuti su scala lineare per tutta la pipeline,
e la compressione tonale avviene solo a fine processo (Filmic RGB, AgX, Sigmoid).

## La pipeline di elaborazione

In darktable i dati attraversano una sequenza fissa di moduli chiamata **pixelpipe**.
L'ordine e' il seguente:

<svg class="pipe" viewBox="0 0 900 220" role="img" aria-label="Pipeline: fase lineare scene-referred, tone mapping, fase display-referred, esportazione"><style>.pipe{width:100%;height:auto;font-family:inherit}.pipe .box{fill:var(--md-code-bg-color);stroke:var(--md-default-fg-color--lighter);stroke-width:1.5}.pipe .accent{stroke:var(--md-accent-fg-color);stroke-width:2.5}.pipe .t{font-size:19px;font-weight:600;fill:var(--md-default-fg-color)}.pipe .s{font-size:14px;fill:var(--md-default-fg-color--light);font-style:italic}.pipe .m{font-size:15px;fill:var(--md-default-fg-color)}.pipe .arr{stroke:var(--md-default-fg-color--light);stroke-width:2;fill:none}.pipe .ah{fill:var(--md-default-fg-color--light)}</style><defs><marker id="pa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="box" x="10" y="20" width="215" height="180" rx="10"/><text class="t" x="117.5" y="62" text-anchor="middle">Fase lineare</text><text class="s" x="117.5" y="92" text-anchor="middle">scene-referred</text><text class="m" x="117.5" y="116" text-anchor="middle">rumore</text><text class="m" x="117.5" y="140" text-anchor="middle">esposizione</text><text class="m" x="117.5" y="164" text-anchor="middle">colore</text><rect class="box accent" x="263" y="20" width="215" height="180" rx="10"/><text class="t" x="370.5" y="62" text-anchor="middle">Tone mapping</text><text class="s" x="370.5" y="92" text-anchor="middle">uno solo tra</text><text class="m" x="370.5" y="116" text-anchor="middle">AgX</text><text class="m" x="370.5" y="140" text-anchor="middle">Filmic RGB</text><text class="m" x="370.5" y="164" text-anchor="middle">Sigmoid</text><rect class="box" x="516" y="20" width="215" height="180" rx="10"/><text class="t" x="623.5" y="62" text-anchor="middle">Fase display</text><text class="s" x="623.5" y="92" text-anchor="middle">display-referred</text><text class="m" x="623.5" y="116" text-anchor="middle">contrasto locale</text><text class="m" x="623.5" y="140" text-anchor="middle">finitura</text><rect class="box" x="769" y="20" width="121" height="180" rx="10"/><text class="t" x="829.5" y="62" text-anchor="middle">Esporta</text><path class="arr" d="M225 110H261" marker-end="url(#pa)"/><path class="arr" d="M478 110H514" marker-end="url(#pa)"/><path class="arr" d="M731 110H767" marker-end="url(#pa)"/></svg>

Il dettaglio completo della pipeline è nella [sezione pipeline](pipeline/index.md).

!!! tip "Prima di tutto"
    Vai in **Preferenze > Elaborazione > Flusso predefinito** e seleziona `scene-referred (agx)`.
    Imposta il tema su `darktable-elegant-grey` per valutare correttamente l'esposizione.

## Sorgenti di questa guida

Questa documentazione aggrega e cita contenuti da cinque famiglie di fonti:

### Documentazione ufficiale

Il riferimento principale è il **manuale utente di darktable 5.6**, in versione offline (file PDF/ebook del manuale, convertito in testo e suddiviso per modulo). È la fonte per le descrizioni dei moduli e per le schede tecniche (scopo, ingresso, elaborazione, uscita). Nelle pagine è citato come «manuale utente darktable 5.6», con il numero di paragrafo.

Le pagine pubblicate online del [manuale utente](https://docs.darktable.org/usermanual/development/en/) sono usate come link di riferimento. Per i contenuti scritti prima dell'adozione della versione 5.6 restano anche le pagine del manuale 4.8, citate come `[^manual-*]`.

### Codice sorgente di darktable

Per **default, intervalli e preset** dei parametri la guida non si fida né della memoria né dei video: i valori sono verificati sul codice sorgente di darktable **5.6.2** (tag `release-5.6.2`). Dove un modulo non è presente in quel tag (per esempio `contrast & texture`, `saturation curve`, `spektrafilm`) la pagina non riporta intervalli e default.

### Community PIXLS.US

**36 articoli** da [pixls.us/articles](https://pixls.us/articles/) (tutorial fotografici) e **31 thread** da [discuss.pixls.us](https://discuss.pixls.us/c/software/darktable) (forum)..

### Community darktable.fr

**746 pagine** dalla community francese [darktable.fr](https://darktable.fr/), inclusi tutorial, guide per versione e FAQ..

### Video tutorial (manualize)

**72 video analizzati** tramite manualize (strumento interno che estrae trascrizioni word-level, capitoli strutturati e consigli operativi dai video). I canali video inclusi sono:

- **A Dabble in Photography** (inglese, ~60 video) — la fonte principale: guide su AgX, Filmic RGB, Sigmoid, Color Balance RGB, maschere AI (SAM2), effetti Orton/Dragan, editing B&W, portrait, landscape, lowlight
- **Fotografare per Stupire** (italiano, 10 video) — tutorial in italiano: interfaccia e catalogazione, bilanciamento del bianco, controllo colore, maschere parametriche, rimozione imperfezioni, riduzione rumore, equalizzatore toni, workflow ritratto

Citati nelle pagine come `[^firststeps]`, `[^pipeline]`, `[^agx-guide]`, ecc.

## Licenza

I testi e i materiali originali di questa guida sono rilasciati con licenza [Creative Commons Attribuzione - Condividi allo stesso modo 4.0 Internazionale (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/deed.it): puoi copiarli, distribuirli e adattarli, anche per scopi commerciali, citando l'autore (Lorenzo Perone), indicando le modifiche e rilasciando le opere derivate con la stessa licenza. Il testo completo è nel file [LICENSE](https://github.com/lorenzoperone/darktable-docs/blob/main/LICENSE) del repository.

La licenza non si estende ai materiali di terzi citati o riprodotti nella guida (documentazione ufficiale, screenshot del software, immagini e contenuti delle fonti elencate sopra), che restano soggetti alle licenze dei rispettivi autori. Quando una pagina adatta materiale di un'altra fonte con licenza compatibile, la fonte è indicata nelle note a piè di pagina.
