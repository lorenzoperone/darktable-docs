# Formati di Esportazione

## Confronto formati

| Formato | Bit | Compressione | Uso | Profilo consigliato |
|---------|-----|-------------|-----|-------------------|
| **JPEG** | 8 | Con perdita (qualità 90–95) | Web, social | sRGB |
| **TIFF** | 16 | Senza perdita | Stampa, archivio | AdobeRGB / ProPhoto |
| **PNG** | 8/16 | Senza perdita | Web con trasparenza | sRGB |
| **EXR** | 16/32 | Senza perdita | Archivio HDR | ProPhoto |
| **WebP** | — | Con/senza perdita | Web moderno | sRGB |

!!! tip "Nuova funzione multi-preset (darktable ≥5.2)"
    A partire dalla versione 5.2, il modulo *export* supporta l’esportazione simultanea in **più formati e preset in un’unica operazione**, senza dover ripetere l’azione per ogni destinazione[^newrelease52]. Ad esempio: esportare una stessa immagine come JPEG (web), TIFF (stampa) e WebP (CDN) con un solo clic, mantenendo i preset attivi anche durante la navigazione tra le immagini nella lighttable[^newrelease52].

!!! tip "Formati moderni: HEIF (darktable 5.6) e AVIF"
    L’**export HEIF** è stato aggiunto in darktable 5.6: si può scegliere tra compressione *lossless* o *lossy* e le opzioni di color subsampling supportate[^heif-56].
    L’export **AVIF** ha guadagnato in darktable 5.4 il **controllo manuale del chroma subsampling** — *auto*, *4:4:4*, *4:2:2* o *4:2:0* — per regolare il compromesso qualità/dimensione[^avif-54].

## Web e social media

| Parametro | Valore |
|-----------|--------|
| Formato | JPEG |
| Qualità | 90: buon compromesso tra dimensione e qualità per la visualizzazione online[^manual] |
| Profilo | sRGB (obbligatorio per browser) |
| Dimensione | `max size` in pixel sul lato lungo, secondo la destinazione[^manual] |
| Ricampionamento | Interpolatore impostato nelle preferenze[^manual] |

!!! info "Qualità JPEG"
    Valori più alti producono file più grandi. Il valore predefinito di darktable (95) è adatto a esportazioni di qualità molto alta (archivio, stampa); per la visualizzazione o il caricamento online il manuale suggerisce 90 come compromesso tra dimensione e qualità[^manual].

## Stampa

| Parametro | Valore |
|-----------|--------|
| Formato | TIFF 16-bit |
| Profilo | AdobeRGB / ICC stampante |
| Risoluzione | Imposta `set size` in cm o inch e il `dpi` richiesto dalla stampa[^manual] |
| Sharpening | Dose extra (la carta ammorbidisce) |

## Archivio master

| Parametro | Valore |
|-----------|--------|
| Formato | TIFF 16-bit o EXR |
| Profilo | ProPhoto RGB |
| Risoluzione | Originale del sensore |
| Compressione | Senza perdita |

## Modulo **export compression metadata batch**

Il modulo *export* in darktable non è un semplice “salva come”: è un sistema integrato di **batch processing**, gestione metadati, compressione intelligente e distribuzione multi-target. Le opzioni principali riguardano **formato e compressione**, **metadati** ed **esportazione di più immagini**.

### Panoramica

Il modulo *export* si trova nella barra laterale destra in modalità *lighttable* e *darkroom*. Quando usato in *lighttable*, esporta tutte le immagini selezionate; in *darkroom*, esporta solo l’immagine corrente (a meno che non siano selezionate altre immagini nella filmstrip). Il suo cuore è la sezione **Format Options**, dove si definiscono i parametri critici di compressione e profilo colore.

### Flusso di lavoro

1. **Seleziona le immagini**: in lighttable, usa `Ctrl+click` o `Shift+click` per selezionare più foto.
2. **Apri il modulo export**: clicca sulla voce *export* nel pannello destro.
3. **Configura lo storage**: scegli *file on disk*, *email*, *web album*, o un backend personalizzato (es. via Lua)[^lua-export].
4. **Imposta le opzioni di formato**: file format, quality, bit depth, compression level.
5. **Personalizza i metadati**: abilita/disabilita gruppi (EXIF, IPTC, geo tags) e definisci formule dinamiche.
6. **Avvia l’esportazione**: clicca *export* → il processo avviene in background con barra di avanzamento.

### Parametri dettagliati

#### `file format`
Formati disponibili (a seconda della build): `JPEG`, `TIFF`, `PNG`, `WebP`, `EXR`, `JPEG 2000`, `XCF`, `JPEG XL`, `AVIF`, `HEIF`, `PDF`, `PPM`, `PFM`.  
Per `TIFF`: abilita `b&w image` per salvare in scala di grigi con un unico canale invece che come canali RGB separati; il file risulta più piccolo[^manual].

#### `quality`
- **JPEG, WebP, JPEG 2000**: range `5–100`[^manual]. Il valore predefinito (95) è adatto a esportazioni di qualità molto alta (archivio, stampa); per la visualizzazione o il caricamento online il manuale suggerisce `90` come compromesso tra dimensione e qualità[^manual].
- **TIFF/PNG**: il parametro non si applica (compressione senza perdita).
- **EXR**: `compression` accetta `uncompressed`, `RLE`, `ZIPS`, `ZIP`, `PIZ`, `PXR24`, `B44`, `DWAA`, `DWAB`[^manual].

#### `compression level`
Disponibile per i formati in cui è selezionabile la compressione. Più alto è il livello, più i dati vengono compressi, al costo di più cicli di CPU[^manual].
- **JPEG**: non applicabile — la qualità determina direttamente il livello di compressione.
- **TIFF**: `compression` = `uncompressed`, `deflate` o `deflate with predictor`; `compression level` = `0–9`[^manual].
- **PNG**: `compression level` = `0–9`[^manual].

#### `bit depth`
- Più bit significano meno posterizzazione e banding nei colori[^manual].
- Valori disponibili: JPEG 8; PNG 8/16; TIFF 8/16/32; EXR 16/32; XCF 8/16/32[^manual].

#### `profile` e `intent`
- `profile`: `sRGB`, `AdobeRGB`, `ProPhoto RGB`, `image settings` (usa il profilo impostato nel modulo *output color profile*).  
- `intent`: `perceptual`, `relative colorimetric`, `saturation`, `absolute colorimetric`.  
  Per stampa su carta fotografica: `relative colorimetric` con `black point compensation` abilitato[^manual].

#### `store masks`
Abilita l’inclusione delle maschere come layer aggiuntivi:
- **TIFF**: salva maschere come layer separati (compatibile con GIMP/Krita).
- **EXR**: salva maschere come canali aggiuntivi (es. `mask_01`, `mask_02`).
- **XCF**: salva maschere come canali nativi di GIMP.  


#### `high quality resampling`
- `yes`: ricampionamento in full-resolution prima del downsampling finale → può dare una qualità migliore, ma è sempre più lento[^manual].  
- `no`: ricampionamento diretto → più veloce.

### Consigli operativi

!!! info "Workflow batch con multi-preset"
    Puoi salvare **preset esportazione con nome descrittivo**, ad esempio:  
    - `web_jpeg_90_srgb` → JPEG, quality=90, sRGB  
    - `print_tiff_16_adobe` → TIFF, 16-bit, AdobeRGB, senza compressione  
    - `archive_exr_piz` → EXR, 32 bit, compression=PIZ, profile=ProPhoto  
    I preset sono accessibili dal menu a tendina in alto nel modulo export e persistono tra le sessioni[^newrelease52].

!!! tip "Gestione conflitti file"
    L’opzione `on conflict` offre quattro opzioni:
    - `create unique filename`: sceglie un nome univoco aggiungendo un numero intero al nome del file in conflitto[^manual].  
    - `overwrite`: sovrascrive i file esistenti, con una sola conferma prima dell'avvio dell'esportazione (non per file); si può disattivare in preferenze > security[^manual].  
    - `overwrite if changed`: sovrascrive il file esistente se la data dell'ultima esportazione memorizzata nel database di darktable non corrisponde alla data dell'ultima modifica del file[^manual].  
    - `skip`: non esporta le immagini il cui file di destinazione esiste già[^manual].

!!! info "Metadati"
    Per alcuni formati di esportazione ci sono limitazioni nell'inclusione dei metadati: consulta le note del manuale sul modulo *export* prima di fare affidamento sui metadati incorporati nel file esportato[^manual]. Non sostituiscono il RAW originale e i sidecar XMP.

### Esempi pratici

#### ✅ Esportazione web ottimizzata (Instagram)
```text
target storage:      file on disk  
filename template:   ${YEAR}/${MONTH}_${DAY}/ig_${FILE_NAME}  
file format:         JPEG  
quality:             90  
bit depth:           8  
set size:            in pixels (for file) → 1080 × 0  
allow upscaling:     no  
high quality resampling: yes  
profile:             sRGB  
intent:              perceptual  
store masks:         off  
metadata:            metadata + tags (no private, no geo)  
```

#### ✅ Archivio master TIFF per stampa fine-art
```text
target storage:      file on disk  
filename template:   ${FILE_FOLDER}/archive/${FILE_NAME}_master  
file format:         TIFF  
bit depth:           16  
compression:         deflate  
compression level:   9  
set size:            by scale (for file) → 1.0  
dpi:                 300  
profile:             AdobeRGB  
intent:              relative colorimetric  
store masks:         on  
develop history:     on  
exif data:           on  
```

#### ✅ Esportazione HDR EXR per compositing
```text
target storage:      file on disk  
filename template:   ${FILE_FOLDER}/hdr/${FILE_NAME}.exr  
file format:         EXR  
bit depth:           32 float  
compression:         piz  
set size:            in pixels → 0 × 0 (originale)  
profile:             ProPhoto RGB  
store masks:         on  
develop history:     off  
exif data:           off  
```

### Risorse

- [darktable User Manual — Export](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/export/) — Documentazione completa del modulo[^manual]  
- [darktable User Manual — Exporting images with Lua](https://docs.darktable.org/usermanual/development/en/lua/exporting-images/) — Come creare backend personalizzati (es. scp, rsync, cloud)[^lua-export]  
- [darktable 5.4 — Batch Editing Guide](https://docs.darktable.org/usermanual/development/en/guides-tutorials/batch-editing/) — Workflow per esportazione multi-immagine coerente[^batch-editing]  
- [A Dabble in Photography — darktable 5.2 New Features](https://www.youtube.com/watch?v=YcLJMaDbfRA) — Demo pratica della funzione multi-preset[^newrelease52]

## Fonti

[^manual]: *darktable User Manual -- Export*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/export/)
[^newrelease52]: *[darktable 5.2 What's New?](https://www.youtube.com/watch?v=YcLJMaDbfRA)* — A Dabble in Photography
[^lua-export]: *darktable User Manual — Exporting images with Lua*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/lua/exporting-images/)
[^batch-editing]: *darktable User Manual — Batch-editing images*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/guides-tutorials/batch-editing/)
[^heif-56]: *darktable 5.6.0 release notes*, [github.com/darktable-org/darktable](https://github.com/darktable-org/darktable/releases/tag/release-5.6.0)
[^avif-54]: *darktable 5.4.0 release notes*, [github.com/darktable-org/darktable](https://github.com/darktable-org/darktable/releases/tag/release-5.4.0)
