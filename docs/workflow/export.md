# Esportazione

L'ultimo atto del flusso di lavoro è la trasformazione del master in un file distribuibile. Le scelte tecniche in questa fase hanno impatto diretto sulla qualità percepita. Per il confronto tra i formati vedi [Formati di esportazione](../export/formats.md); qui il focus è sul flusso di lavoro e sui parametri del modulo *export*.[^manual-export]

## Esportazione per il web

| Parametro | Valore consigliato | Note |
|-----------|-------------------|------|
| **Formato** | JPEG | Formato compresso con perdita, adatto alla visualizzazione su schermo |
| **Qualità** | 90 | Il manuale suggerisce 90 come buon compromesso tra dimensione e qualità per la visualizzazione o il caricamento online; il valore predefinito (95) è pensato per archivio e stampa[^manual-export] |
| **Profilo colore** | sRGB | Scelta prudente per la visualizzazione su schermo (indicazione dell'autore). Con `image settings` si rispetta il modulo *output color profile* di ogni immagine[^manual-export][^output-profile] |
| **Dimensione** | `max size` in pixel | Imposta il lato massimo in base alla destinazione; `0` su una dimensione significa nessun vincolo[^manual-export] |
| **Ricampionamento** | `high quality resampling` | Elabora l'immagine a piena risoluzione e la riduce solo alla fine: può dare una qualità migliore ma è sempre più lento[^manual-export] |
| **Dithering** | Valuta il modulo *dither or posterize* | Il manuale lo cita per attenuare il banding (posterizzazione) nei gradienti[^dither-or-posterize] |

!!! tip "Multi-preset"
    Espandendo la sezione *multi-preset export* puoi esportare ogni immagine selezionata con più preset in un'unica operazione (ad esempio in più dimensioni per un sito web). Ogni preset deve avere un percorso file diverso, altrimenti i file si sovrascrivono a vicenda.[^manual-export]

!!! warning "Verifica sovrascrittura"
    Controlla l'opzione `on conflict` prima di esportare per non perdere file precedenti. In modalità *overwrite* darktable chiede una conferma una tantum prima dell'avvio del lavoro (disattivabile in preferenze > security).[^manual-export]

### Esempio: tre versioni per una galleria web

Crea un preset di esportazione per ciascuna versione, con un `filename template` diverso (ad esempio una sottocartella per versione), e selezionali insieme nel *multi-preset export*:

- `web/piccola`: JPEG, `max size` ridotto, per le miniature
- `web/media`: JPEG, qualità 90, `max size` intermedio
- `web/grande`: JPEG, qualità 90, `max size` maggiore

I nomi dei preset e le dimensioni sono un'organizzazione d'esempio: scegli i valori in base al sito di destinazione.[^manual-export]

Se vuoi applicare solo in esportazione un'elaborazione specifica (ad esempio una nitidezza più forte per i file ridotti), usa l'opzione `style` del modulo: gli elementi dello stile vengono aggiunti temporaneamente alla history e non sovrascrivono quella originale.[^manual-export]

## Esportazione per la stampa

| Parametro | Valore consigliato | Note |
|-----------|-------------------|------|
| **Formato** | TIFF 16-bit | Formato senza perdita; in alternativa JPEG a qualità alta (95 è il default pensato per la stampa)[^manual-export] |
| **Profilo colore** | Profilo ICC della stampante, se disponibile | Il profilo di esportazione è il punto d'ingresso della trasformazione verso il profilo della stampante[^manual-export] |
| **Risoluzione** | `set size` in cm o inch e `dpi` | I pixel sono calcolati automaticamente; il dpi è scritto anche nell'Exif[^manual-export] |
| **Sharpening** | Eventuale stile applicato in esportazione | Il manuale cita come esempio uno stile con nitidezza maggiore per i file ridotti[^manual-export] |
| **Compressione TIFF** | `uncompressed`, `deflate` o `deflate with predictor` | Il livello (`compresslevel`) va da 0 a 9; più alto significa più compressione e più CPU[^darktable-cli][^manual-export] |
| **Dithering** | In genere non necessario in 16-bit | Più bit per canale significano meno posterizzazione[^manual-export] |

darktable permette di specificare le dimensioni in cm o pollici e calcola automaticamente i pixel in base al `dpi`.
Esempio: per una stampa 30×45 cm a 300 dpi, imposta `set size = in cm (for print)`, `max size = 30 × 45`, `dpi = 300`. Il calcolo (30 cm = 11,81 in × 300 ≈ 3543 px; 45 cm = 17,72 in × 300 ≈ 5315 px) dà circa **3543 × 5315 px**, a patto che l'immagine originale abbia abbastanza pixel o che `allow upscaling` sia attivo.[^manual-export]

## Archivio master

Per l'archivio a lungo termine una scelta ragionevole (indicazione dell'autore) è un formato senza perdita:

- **Formato**: TIFF 16-bit (o EXR)
- **Profilo**: un profilo di lavoro ampio, ad esempio ProPhoto RGB (`image settings` rispetta quanto impostato nel modulo *output color profile*)[^output-profile]
- **Risoluzione**: dimensioni originali (`max size = 0 × 0`, dopo il crop)[^manual-export]
- **Compressione**: senza perdita (per TIFF `uncompressed`, `deflate` o `deflate with predictor`; per EXR vedi [Formati di esportazione](../export/formats.md))[^darktable-cli]
- **Masks**: `store masks` salva le maschere come livelli aggiuntivi (TIFF) o come canali (EXR e XCF)[^manual-export]

!!! note "Metadati"
    Per alcuni formati valgono limitazioni sull'inclusione dei metadati: il manuale le descrive nella sezione del modulo *export* dedicata ai metadati.[^manual-export]

Questo file master è il punto di partenza per qualsiasi futura ri-esportazione.

## Esportazione batch

Nel lighttable, seleziona le immagini, configura il modulo *export* e premi **start export**. L'esportazione parte come lavoro in background: una barra nel pannello sinistro mostra l'avanzamento, una notifica segnala il completamento di ogni file e puoi interrompere il lavoro con la «x» accanto alla barra.[^manual-export]

### Ottimizzazione per i batch

- `high quality resampling` elabora l'immagine a piena risoluzione e la riduce alla fine: qualità potenzialmente migliore, ma sempre più lento.[^manual-export]
- Con `allow upscaling = no` le dimensioni esportate non superano quelle dell'originale (dopo il crop).[^manual-export]
- `on conflict = overwrite if changed` sovrascrive il file solo se l'ultima esportazione registrata nel database non coincide con data/ora dell'ultima modifica del file.[^manual-export]

## Preset, stili e automazione

### Preset: singolo modulo

Un preset è un insieme salvato di impostazioni per un singolo modulo; si gestisce dal menu dei preset nell'intestazione del modulo:[^manual-presets]

1. Configura il modulo come desideri
2. Apri il menu dei preset del modulo
3. Salva le impostazioni come nuovo preset

### Stili: ricetta completa

Uno stile è una raccolta di impostazioni multi-modulo:[^manual-styles]

1. Rifinisci un'immagine fino al look desiderato
2. Nel lighttable, usa il modulo **styles** per creare lo stile
3. Includi solo i moduli che vuoi riutilizzare
4. Dai un nome significativo

!!! danger "Modalità sovrascrittura"
    Applicare uno stile in modalità *overwrite* sostituisce la history stack dell'immagine di destinazione. Se hai già fatto regolazioni, usa la modalità *append*.[^manual-styles]

### Batch editing a due fasi

Per serie con condizioni di luce variabili, il manuale propone di separare la correzione di base (profilo di calibrazione colore) dal look creativo; incolla la history in modalità *append* per non perdere il lavoro già fatto.[^manual-batch]

1. Correzione di base: ricava il profilo per ogni setup di luce e applicalo alle foto dello stesso setup
2. Look creativo: costruiscilo su un'immagine di riferimento, copia solo i moduli artistici (non la calibrazione colore) e incollali in modalità *append* sull'intera serie
3. Rifinisci foto per foto dove serve

## Parametri del modulo export

Il modulo *export* ha tre sezioni principali: *storage options*, *format options* e *global options*.[^manual-export]

### Storage options

| Parametro | Valori | Note |
|-----------|--------|------|
| `target storage` | file su disco, appunti di sistema, template LaTeX, vari album web | Alcuni target chiedono informazioni aggiuntive (nome file, account)[^manual-export] |
| `filename template` | Variabili darktable | Esempio: `$(SEQUENCE)` registra il numero progressivo dell'immagine esportata[^manual-export][^variables] |
| `on conflict` | `create unique filename`, `overwrite`, `overwrite if changed`, `skip` | `create unique filename` aggiunge un intero al nome in conflitto; `skip` non esporta se il file esiste[^manual-export] |

### Format options

| Parametro | Valori | Note |
|-----------|--------|------|
| `file format` | Dipende dal formato scelto | Compaiono opzioni aggiuntive in base al formato[^manual-export] |
| `quality` | JPEG, WebP, J2K: 5–100 | Default JPEG 95 (archivio, stampa); 90 come compromesso per web e upload[^manual-export][^darktable-cli] |
| `bit depth` | Dipende dal formato | Più bit significano meno posterizzazione/banding[^manual-export] |
| `compression` / `compression level` | Dipende dal formato | TIFF: `uncompressed`, `deflate`, `deflate with predictor`, livello 0–9; PNG: 0–9; EXR: nove tipi di compressione[^darktable-cli] |
| `b&w image` | Solo TIFF | Salva il monocromatico come un solo canale di grigio (file più piccoli) invece di tre canali RGB[^manual-export] |

### Global options

| Parametro | Valori | Note |
|-----------|--------|------|
| `set size` | `in pixels`, `in cm`, `in inch`, `by scale` | `in cm`/`in inch` calcolano i pixel dal `dpi`; `by scale` è un moltiplicatore (0.5 dimezza larghezza e altezza)[^manual-export] |
| `dpi` | Impostabile con le unità cm/inch | Salvato nell'Exif dell'immagine esportata; con `in pixels` o `by scale` è impostato automaticamente a 300[^manual-export] |
| `max size` | Larghezza × altezza | `0` su una dimensione = nessun vincolo; entrambe a `0` = dimensioni originali (dopo il crop)[^manual-export] |
| `allow upscaling` | `yes` / `no` | Con `no` l'output non supera le dimensioni dell'originale; usa l'interpolatore impostato nelle preferenze[^manual-export] |
| `high quality resampling` | `yes` / `no` | Elabora a piena risoluzione e riduce alla fine; migliore qualità in certi casi, ma sempre più lento[^manual-export] |
| `store masks` | `yes` / `no` | Maschere come livelli (TIFF) o canali (EXR, XCF)[^manual-export] |
| `profile` | Profilo di output | `image settings` rispetta il modulo *output color profile* della singola immagine[^manual-export] |
| `intent` | Intento di rendering | Definisce come sono trattati i colori fuori gamut[^manual-export] |
| `style` | Uno stile salvato | Gli elementi dello stile sono aggiunti temporaneamente alla history; quella originale non è modificata[^manual-export] |
| `mode` | `replace` / `append` | Con `append` gli elementi dello stile diventano istanze separate sopra quelle esistenti, che restano attive[^manual-export] |

### Variabili per il filename template

Il `filename template` usa le variabili darktable, nella forma `$(NOME)`. Alcuni esempi presenti nel manuale:[^variables]

| Categoria | Esempi |
|----------|--------|
| **File** | `$(FILE.FOLDER)`, `$(FILE.NAME)`, `$(FILE.EXTENSION)` |
| **Data (import/export)** | `$(YEAR)`, `$(MONTH)`, `$(MONTH.LONG)`, `$(MONTH.SHORT)` |
| **Exif** | `$(EXIF.YEAR)`, `$(EXIF.ISO)`, `$(EXIF.EXPOSURE)`, `$(EXIF.APERTURE)` |
| **Geolocalizzazione** | `$(LATITUDE)`, `$(GPS.LATITUDE)`, `$(GPS.LOCATION)` |
| **Tag** | `$(TAGS)`, `$(IMAGE.TAGS)`, `$(CATEGORY[n,category])` (tag di livello n di una categoria) |

## Esportazione da riga di comando

`darktable-cli` esporta senza interfaccia grafica. L'input può essere un file o una cartella; con una cartella di destinazione conviene indicare il formato con `--out-ext`. Le opzioni del formato si passano con `--core --conf plugins/imageio/format/<FORMATO>/<OPZIONE>=<VALORE>` e valgono solo per quell'esecuzione.[^darktable-cli]

```bash
darktable-cli \
  /percorso/raw/ \
  /percorso/export/ \
  --width 3543 \
  --height 5315 \
  --hq true \
  --out-ext tif \
  --core --conf plugins/imageio/format/tiff/bpp=16 \
  --core --conf plugins/imageio/format/tiff/compress=2
```

Questo comando esporta le immagini in TIFF a 16 bit entro 3543 × 5315 px, con compressione `deflate with predictor` (`compress=2`; `0` = uncompressed, `1` = deflate) e ricampionamento ad alta qualità (`--hq`, default true). Per applicare uno stile servono `--style <nome>` e il percorso della configurazione (`--core --configdir ~/.config/darktable`).[^darktable-cli]

## Risoluzione dei problemi

- **File esportati più piccoli del previsto**: controlla `max size` e `allow upscaling`; con entrambe le dimensioni a `0` l'output ha le dimensioni originali dopo il crop.[^manual-export]
- **Un file esistente non viene riesportato**: controlla `on conflict` (con `skip` o `overwrite if changed` il file può essere saltato).[^manual-export]
- **Tag gerarchici**: l'opzione di preferenze *omit hierarchy in simple tag lists* fa includere nell'elenco semplice solo l'ultima parte della gerarchia (`foo|bar|baz` diventa `baz`).[^manual-export]

## Risorse

- [Manuale utente di darktable 5.6 — export](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/export/)
- [Manuale utente di darktable 5.6 — variabili](https://docs.darktable.org/usermanual/development/en/special-topics/variables/)
- [Manuale utente di darktable 5.6 — darktable-cli](https://docs.darktable.org/usermanual/development/en/special-topics/program-invocation/darktable-cli/)

## Fonti

[^manual-export]: Manuale utente di darktable 5.6 — Export, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/export/)
[^manual-presets]: Manuale utente di darktable 5.6 — Presets, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/darkroom/processing-modules/presets/)
[^manual-styles]: Manuale utente di darktable 5.6 — Styles, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/styles/)
[^manual-batch]: Manuale utente di darktable 5.6 — Batch-editing images, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/guides-tutorials/batch-editing/)
[^variables]: Manuale utente di darktable 5.6 — Variables, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/special-topics/variables/)
[^darktable-cli]: Manuale utente di darktable 5.6 — darktable-cli, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/special-topics/program-invocation/darktable-cli/)
[^output-profile]: Manuale utente di darktable 5.6 — Output color profile, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/output-color-profile/)
[^dither-or-posterize]: Manuale utente di darktable 5.6 — Dither or posterize, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/dither-or-posterize/)
