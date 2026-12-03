# Importazione e organizzazione

Il post-processing non inizia con la manipolazione dei pixel, ma con l'ingresso delle immagini nella libreria. In darktable {{ dt_version }} ogni immagine deve prima essere aggiunta alla libreria con il modulo **import** della vista *lighttable*: questo crea una voce nel database, con cui darktable tiene traccia delle modifiche.[^import-review] Le modifiche sono non distruttive e, se abilitato, vengono salvate anche in file sidecar XMP accanto alle immagini.[^storage]

## Le tre modalità di importazione

Il modulo **import** offre tre pulsanti.[^import-review]

| Pulsante | Cosa fa |
|---|---|
| *add to library* | Aggiunge le immagini alla libreria senza copiarle né spostarle: i file restano dove sono. Legge i metadati dai file e dall'eventuale sidecar XMP; se l'immagine è già nel database, carica le modifiche apportate al sidecar. |
| *copy & import* | Copia le immagini nella posizione di archiviazione, secondo il pattern di nomi definito in *preferences > import*, poi aggiunge le **copie** alla libreria. Gli originali non vengono modificati né spostati. Un eventuale sidecar XMP esistente **non** viene letto, copiato o usato. |
| *copy & import from camera* | Copia le immagini da una fotocamera collegata alla destinazione indicata dal pattern di nomi e aggiunge le copie alla libreria. |

Per i primi due, il dialogo di importazione permette di scegliere un *place* (posizione comune, per esempio la cartella Immagini o un dispositivo montato) e una cartella dall'albero. L'elenco dei file è selezionato per intero per impostazione predefinita; puoi vedere le miniature con l'icona dedicata e usare i pulsanti *all* e *none*. Conferma con Invio o con il pulsante in basso a destra, annulla con Esc.[^import-module]

### Importazione da fotocamera

1. Collega la fotocamera con un cavo USB. Se il sistema la monta automaticamente, smontala prima: darktable non può accedervi finché è occupata.
2. Se non compare nel modulo **import**, premi *scan for devices*.
3. Passando il mouse sull'etichetta della fotocamera, un tooltip mostra modello e versione del firmware.
4. Se la fotocamera non è già montata, premi *mount camera*; poi usa *copy & import from camera*. Per scattare direttamente da darktable esiste anche *tethered shoot*, e *unmount camera* rilascia la fotocamera per altre applicazioni.[^import-module][^import-review]

### Parametri del modulo

Espandendo l'etichetta *parameters* compaiono le opzioni seguenti, conservate tra una sessione e l'altra e salvabili come preset del modulo.[^import-module]

- *ignore exif rating*: ignora il voto contenuto nei dati Exif e usa il valore fisso indicato sotto.
- *initial rating*: voto iniziale, da 0 a 5 stelle, assegnato alle immagini appena importate (predefinito 1).
- *apply metadata*: imposta metadati e/o tag all'importazione. Compare l'elenco dei campi *visibili* del *metadata editor*; i campi compilati vengono aggiunti alle immagini importate. Un doppio clic su un'etichetta azzera il campo.
- *tags*: tag aggiuntivi da applicare per impostazione predefinita, come elenco separato da virgole; si possono scegliere anche i preset del modulo *tagging*.

Se *preferences > storage > create XMP files* è impostato su *never*, compare una colonna aggiuntiva «from XMP» per escludere l'importazione dei metadati dai file XMP.

## Dove vengono copiati i file: preferences > import

I pattern usati da *copy & import* e *copy & import from camera* (e dalle riprese in tethering) si definiscono in *preferences > import*. Il pattern ha tre parti: cartella base, nome del film roll (specifico della sessione di importazione) e nome del file.[^pref-import]

| Opzione | Predefinito |
|---|---|
| *base filmroll's directory naming pattern* | `$(PICTURES_FOLDER)/Darktable` |
| *filmroll naming pattern* | `$(YEAR)$(MONTH)$(DAY)_$(JOBCODE)` |
| *file naming pattern* | `$(YEAR)$(MONTH)$(DAY)_$(SEQUENCE).$(FILE_EXTENSION)` |
| *keep original filename* | disattivato |

*keep original filename* mantiene il nome originale invece del pattern quando importi da fotocamera o scheda. Le variabili disponibili includono, tra le altre, `$(HOME)`, `$(PICTURES_FOLDER)`, `$(USERNAME)`, `$(FILE_NAME)`, `$(FILE_EXTENSION)`, `$(JOBCODE)` (identificatore dell'importazione), `$(SEQUENCE)` (numero progressivo nell'importazione), `$(ID)`, quelle con la data e l'ora di importazione (`$(YEAR)`, `$(MONTH)`, `$(DAY)` ecc.) e quelle con la data di scatto letta dall'Exif (`$(EXIF_YEAR)`, `$(EXIF_MONTH)`, `$(EXIF_DAY)`, `$(EXIF_HOUR)`, `$(EXIF_MINUTE)`, `$(EXIF_SECOND)`, `$(EXIF_ISO)`). L'elenco completo è nel manuale.[^pref-import]

!!! tip "Data di scatto o data di importazione"
    `$(YEAR)`, `$(MONTH)` e `$(DAY)` si riferiscono alla data di **importazione**; per organizzare le cartelle in base alla data di **scatto** usa le variabili `$(EXIF_*)`, che dipendono dai dati Exif presenti nel file.

Una struttura di cartelle con anno e evento, per esempio `2026/04_NomeEvento`, mantiene l'ordine cronologico e la leggibilità; è una convenzione personale, non un requisito di darktable.

## File sidecar XMP

Le modifiche sono salvate nel database della libreria e, se abilitato, anche in file XMP accanto ai RAW. In *preferences > storage > XMP sidecar files*, l'opzione *create XMP files* stabilisce quando scrivere i sidecar per la prima volta: *never*, *on import* (alla prima aggiunta alla libreria) o *after edit* (alla prima modifica o aggiunta di un tag). Il manuale raccomanda *on import* o *after edit*, perché i sidecar proteggono dalla perdita di dati se il database si corrompe (predefinito: *on import*).[^storage]

Altre opzioni della stessa sezione: *look for updated XMP files on startup* controlla all'avvio se altri programmi hanno modificato gli XMP e permette di scegliere quali ricaricare (predefinito: disattivato). Nei file sidecar creati da darktable esiste anche il tipo DTDATA, che contiene dati per pixel (per esempio maschere raster importate) ed è creato solo quando serve e solo se la scrittura dei sidecar non è su *never*.[^sidecar]

!!! warning "Archivi su disco esterno o NAS"
    Per sviluppare immagini conservate su un archivio esterno (NAS, dischi esterni) il manuale prevede la funzione **local copies**: dal modulo *actions on selection* si crea una copia locale (*copy locally*), che darktable usa quando presente anche se l'archivio non è collegato; al ritorno dell'archivio si sincronizzano gli XMP con *resync local copy*.[^sidecar]

## Cernita e valutazione

Il manuale propone un processo di cernita incrementale basato sul voto a stelle, che sfrutta il fatto che le immagini appena importate hanno 1 stella (predefinito di *initial rating*).[^import-review]

1. Imposta la vista della *lighttable* per mostrare solo le immagini con esattamente 1 stella, con l'impostazione *view* del pannello superiore. Puoi restringere ulteriormente con il modulo *collections*. Scorri le immagini: scarta quelle sfocate o inutilizzabili con **R** (reject) oppure **0** (zero stelle), mentre **2** le promuove alla fase successiva. Le immagini che non hanno più 1 stella spariscono dalla vista; prosegui finché non ne restano.
2. Mostra solo le immagini a 2 stelle, valutale con più attenzione e decidi se promuoverle a 3 stelle o riportarle a un voto inferiore.
3. Mostra le immagini a 3 stelle: fai modifiche rapide e prove nella vista *darkroom* per capire se meritano ulteriore lavoro; se il risultato ti soddisfa, promuovile a 4 stelle.
4. Sulle immagini a 4 stelle completa l'editing ed esporta; poi portale a 5 stelle per indicare che l'elaborazione è conclusa.

### Voti, scarti ed etichette colore

- Con il cursore sopra una miniatura, i tasti **0**-**5** impostano le stelle e **R** scarta l'immagine; premendo di nuovo **R** lo scarto viene annullato. Lo stesso si può fare cliccando sulle stelle sovrapposte alle miniature o nel pannello inferiore. Con più immagini selezionate, il tasto agisce su tutte.[^rating]
- Cliccando una seconda volta la prima stella il voto torna a zero; questo comportamento si cambia in *preferences > lighttable*.[^rating]
- Ogni immagine può avere una o più etichette colore (rosso, giallo, verde, blu, viola), impostate con **F1**-**F5**. Con più immagini selezionate, l'etichetta è aggiunta a tutte se almeno una non la possiede, altrimenti è rimossa da tutte. Le etichette sono un'alternativa ai voti oppure possono affiancarli, e si possono usare come filtro nel modulo *collections*. Il significato di ciascun colore lo decidi tu: con il clic destro puoi assegnare una descrizione, visibile solo nel tooltip.[^rating]
- Per ispezionare la nitidezza, tieni premuto **W** per vedere l'immagine sotto il cursore a ingrandimento pieno; **Ctrl+W** evidenzia anche le zone a fuoco (serve la miniatura JPEG incorporata, presente nella maggior parte dei RAW). Con **F** l'anteprima resta fissa e puoi ingrandire e spostarti, come in modalità culling; **F** o Esc riportano alla vista precedente.[^import-review]

!!! warning "Cancellazione definitiva"
    Se lo spazio è critico, il manuale suggerisce di eliminare in modo permanente le immagini scartate o a 0 stelle, selezionandole e usando *delete / delete (trash)* nel modulo *actions on selection*. L'azione rimuove dalla libreria le immagini e i relativi sidecar XMP e DTDATA e, se non restano duplicati, anche il file immagine. Se il file va davvero nel cestino o viene eliminato in modo irreversibile, e se viene chiesta conferma, dipende da opzioni in *preferences > security*. Fallo solo per immagini che non ti serviranno più. *remove*, invece, toglie le immagini dalla libreria senza cancellare i file.[^selected]

## Importare i sidecar di Lightroom

All'importazione darktable controlla se l'immagine ha un sidecar XMP. Oltre ai propri formati (`<basename>.<extension>.xmp` e `<basename>_<numero>.<extension>.xmp`) cerca anche `<basename>.xmp`, il formato di Lightroom: questi file vengono letti ma mai riscritti, e dopo l'importazione darktable crea un proprio file XMP con la sua convenzione.[^sidecar-import]

Dai sidecar di Lightroom vengono caricati: tag (anche gerarchici), etichette colore, voti e informazioni GPS.[^sidecar-import]

Le impostazioni di sviluppo vengono convertite automaticamente all'ingresso nella vista *darkroom*, se è presente il sidecar corrispondente. Il risultato non sarà mai identico a quello dell'altro programma, perché i motori di elaborazione sono diversi: servono in genere ulteriori regolazioni. Operazioni gestite:[^sidecar-import]

| Da Lightroom | Modulo darktable |
|---|---|
| ritaglio | *crop* |
| angolo di raddrizzamento | *rotate and perspective* |
| livello del nero, esposizione | *exposure* |
| vignettatura | *vignetting* |
| clarity | *local contrast* |
| curva dei toni | *tone curve* |
| HSL | *color zones* |
| split-toning | *split-toning* |
| grana | *grain* |
| rimozione macchie | *retouch* |

Esposizione e livello del nero si sommano all'esposizione predefinita di darktable invece di sostituirla; il profilo di lavoro nel modulo *input color profile* viene impostato su ProPhoto RGB lineare, lo spazio usato da Lightroom; le curve dei toni che non modificherebbero l'immagine non vengono importate. Gli elementi creati sono etichettati «lr import» nella *history stack*.[^sidecar-import]

Cosa non è convertito: il manuale elenca solo le operazioni della tabella; per tutto il resto (per esempio correzioni obiettivo, nitidezza e riduzione del rumore, maschere) non c'è conversione documentata.

## Tag e metadati

I tag si gestiscono nel modulo *tagging* e sono salvati sia nel database sia nei sidecar XMP. I tag gerarchici si creano con il carattere `|` per separare i livelli (per esempio `places|England|London`). Un nodo libero (per esempio `places|England`) può essere reso esplicito con *set as a tag* nel menu del modulo, così da essere associato implicitamente a tutte le immagini con i suoi sotto-tag. L'opzione *parents* decide se mostrare le categorie genitrici dei tag.[^tagging]

## Risorse

- [Manuale darktable — Import & review](https://docs.darktable.org/usermanual/development/en/overview/workflow/import-review/)
- [Manuale darktable — modulo import](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/import/)
- [Manuale darktable — preferenze: import](https://docs.darktable.org/usermanual/development/en/preferences-settings/import/)
- [Manuale darktable — importare sidecar di altre applicazioni](https://docs.darktable.org/usermanual/development/en/overview/sidecar-files/sidecar-import/)

## Fonti

[^import-review]: *darktable user manual — import & review*, [docs.darktable.org/usermanual/development/en/overview/workflow/import-review/](https://docs.darktable.org/usermanual/development/en/overview/workflow/import-review/)
[^import-module]: *darktable user manual — module reference: import*, [docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/import/](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/import/)
[^pref-import]: *darktable user manual — preferences: import*, [docs.darktable.org/usermanual/development/en/preferences-settings/import/](https://docs.darktable.org/usermanual/development/en/preferences-settings/import/)
[^storage]: *darktable user manual — preferences: storage*, [docs.darktable.org/usermanual/development/en/preferences-settings/storage/](https://docs.darktable.org/usermanual/development/en/preferences-settings/storage/)
[^sidecar]: *darktable user manual — sidecar files*, [docs.darktable.org/usermanual/development/en/overview/sidecar-files/sidecar/](https://docs.darktable.org/usermanual/development/en/overview/sidecar-files/sidecar/)
[^sidecar-import]: *darktable user manual — importing sidecar files generated by other applications*, [docs.darktable.org/usermanual/development/en/overview/sidecar-files/sidecar-import/](https://docs.darktable.org/usermanual/development/en/overview/sidecar-files/sidecar-import/)
[^rating]: *darktable user manual — star ratings & color labels* (lighttable, digital asset management), [docs.darktable.org/usermanual/development/en/lighttable/digital-asset-management/star-color/](https://docs.darktable.org/usermanual/development/en/lighttable/digital-asset-management/star-color/)
[^selected]: *darktable user manual — module reference: actions on selection*, [docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/selected-image/](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/lighttable/selected-image/)
[^tagging]: *darktable user manual — tagging*, [docs.darktable.org/usermanual/development/en/module-reference/utility-modules/shared/tagging/](https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/shared/tagging/)
