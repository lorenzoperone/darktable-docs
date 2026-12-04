# Stili e automazione

Preset e stili sono gli strumenti che trasformano un flusso manuale in uno veloce e consistente.[^manual-presets][^manual-styles]

## Preset vs. stili

| | Preset | Stile |
|---|--------|-------|
| **Ambito** | Singolo modulo | Più moduli |
| **Auto-applicazione** | Sì, in base ai dati Exif (solo moduli di elaborazione)[^manual-presets] | No: si applica a mano o su più immagini |
| **Formato file** | Interno al database | `.dtstyle` (XML, esportabile)[^manual-styles] |
| **Uso tipico** | Lens correction per obiettivo, impostazioni per fascia ISO | Look completo su più moduli |

## Creare un preset

1. Configura il modulo
2. Menu dei preset del modulo > **store new preset**
3. Nome descrittivo
4. Condizioni Exif per l'auto-applicazione (opzionale)[^manual-presets]

I criteri di auto-applicazione e le regole per riapplicare i preset automatici sono descritti in [Preset e istanze multiple](../pipeline/preset-istanze.md).

## Creare uno stile

1. Edita un'immagine fino al look desiderato
2. Lighttable > modulo **styles** > **create**
3. Scegli quali elementi della history stack includere nello stile. Per ogni modulo puoi anche scegliere «reset»: il modulo entra nello stile ma con tutti i controlli allo stato iniziale (come se avessi premuto il suo pulsante di reset)
4. Assegna un nome univoco e, se vuoi, una descrizione. Con il carattere `|` nel nome crei categorie: «print|tone curve +0.5 EV» crea la categoria «print» con lo stile «tone curve +0.5 EV» al suo interno[^manual-styles]

!!! danger "Sovrascrittura"
    Il modo **overwrite** sostituisce la history stack dell'immagine di destinazione, e non si può recuperare. Usa **append** se hai già delle regolazioni, oppure attiva **create duplicate** per applicare lo stile a un duplicato dell'immagine.[^manual-styles]

### Maschere negli stili

Le maschere dei moduli inclusi in uno stile vengono salvate con lo stile, forme comprese, e ricostruite su ogni immagine a cui lo stile viene applicato.[^manual-styles]

| Elemento della maschera | Nello stile? |
|-------------------------|--------------|
| Maschere disegnate (forme, ad es. path) | Sì, salvate con lo stile e ricostruite su ogni immagine |
| Oggetti AI memorizzati come pixel | No: appartengono a una sola immagine e restano fuori dallo stile |

Quando uno stile contiene oggetti AI memorizzati come pixel, darktable chiede conferma, indicando i moduli interessati. Per mantenere un oggetto AI in uno stile, crealo con l'opzione **apply as paths** selezionata.[^manual-styles]

### Modificare uno stile

L'opzione **edit** apre una finestra con i moduli già presenti nello stile (in alto) e quelli disponibili nella history stack dell'immagine sorgente (in basso). Quest'ultima compare solo se è selezionata *una* immagine. Puoi aggiungere o togliere moduli, o aggiornarli dalla history stack sorgente; con **duplicate** crei un nuovo stile invece di sovrascrivere quello esistente.[^manual-styles]

## Applicare uno stile durante l'esportazione

Il modulo *export* permette di scegliere uno stile che darktable combina con la history stack esistente per generare l'immagine di uscita. Le voci dello stile sono aggiunte solo temporaneamente: la history stack originale non viene sovrascritta. Con la modalità **append** le voci dello stile diventano istanze separate dei moduli, sopra quelle esistenti; con **replace** sostituiscono la history stack dell'immagine.[^manual-export]

## Batch editing

### Copia/incolla history stack

1. Edita un'immagine master
2. ++ctrl+c++ copia la history stack (++ctrl+shift+c++ per la copia selettiva)
3. Seleziona le immagini di destinazione
4. ++ctrl+v++ incolla; scegli la modalità **append** per non perdere le regolazioni già presenti[^manual-batch]

## Backup e condivisione degli stili

Gli stili vengono salvati come file `.dtstyle` in formato XML. Per condividerli:

1. Lighttable > modulo **styles** > seleziona lo stile > **export**: salva lo stile su disco come file `.dtstyle`
2. Per importare: **import** > seleziona il file `.dtstyle`; se esiste già uno stile con lo stesso nome, darktable chiede se sovrascriverlo[^manual-styles]

## Risorse

- [darktable User Manual — Presets](https://docs.darktable.org/usermanual/development/en/darkroom/processing-modules/presets/)
- [darktable User Manual — Styles](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/styles/)
- [darktable User Manual — Batch-editing](https://docs.darktable.org/usermanual/development/en/guides-tutorials/batch-editing/)

## Fonti

[^manual-presets]: *Manuale utente di darktable 5.6 — Presets*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/darkroom/processing-modules/presets/)
[^manual-styles]: *Manuale utente di darktable 5.6 — Styles*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/styles/)
[^manual-export]: *Manuale utente di darktable 5.6 — Export*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/export/)
[^manual-batch]: *Manuale utente di darktable 5.6 — Batch-editing*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/guides-tutorials/batch-editing/)
