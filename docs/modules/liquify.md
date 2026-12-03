# Fluidifica (liquify)

Il modulo **liquify** (scopo creativo; input e output lineari, RGB, scene-referred) permette di spostare i pixel dell'immagine applicando distorsioni in stile libero a parti specifiche della foto. Utilizza un sistema basato su nodi (punti, linee e curve) per definire percorsi e aree di influenza.[^liquify-manual]

Liquify consuma molte risorse di sistema.[^liquify-manual] Mentre il modulo è attivo mostra l'immagine non ritagliata, eventualmente con il rettangolo di crop sovrapposto come guida, così puoi prelevare pixel anche da aree esterne al taglio corrente.[^liquify-manual][^v4.6-notes]

## Panoramica

Il funzionamento di liquify si basa su tre concetti fondamentali:[^liquify-manual]

1.  **Nodi**: Ogni strumento (punto, linea, curva) è composto da nodi.
2.  **Raggio (Radius)**: Definisce l'area circolare attorno al nodo in cui avviene la distorsione.
3.  **Vettore di forza (Strength vector)**: Indica la direzione e l'intensità dello spostamento dei pixel.

È importante notare che ogni istanza del modulo è limitata a un massimo di **100 nodi**. Se si necessita di più nodi, è necessario aggiungere un'altra istanza del modulo alla pipeline.[^liquify-manual]

!!! warning "Impatto sulle prestazioni"
    Il modulo liquify consuma molte risorse.[^liquify-manual] Durante lo zoom e il pan nella vista centrale le sue trasformazioni vengono ignorate, per migliorare la reattività dell'interfaccia.[^v5.4-notes] Se riscontri rallentamenti, riduci il numero di nodi (il manuale non indica altri rimedi).

## Flusso di lavoro consigliato

Sequenza d'uso, ricostruita dalle azioni descritte nel manuale:[^liquify-manual]

<svg class="pipe" viewBox="0 0 900 246" role="img" aria-label="1. Attiva liquify → 2. Scegli strumento (punto, linea, curva) → 3. Crea nodi sull'immagine → 4. Regola raggio, forza, piumatura → 5. Strumento nodo (mostra e modifica i controlli)"><defs><marker id="pa-liquify1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="144.0" y="57.4" text-anchor="middle">1. Attiva liquify</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">2. Scegli strumento</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">(punto, linea, curva)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Crea nodi</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">sull'immagine</text><rect class="pipe-box" x="163.0" y="130" width="268.0" height="106" rx="10"/><text class="pipe-t" x="297.0" y="177.4" text-anchor="middle">4. Regola raggio,</text><text class="pipe-m" x="297.0" y="197.4" text-anchor="middle">forza, piumatura</text><rect class="pipe-box" x="469.0" y="130" width="268.0" height="106" rx="10"/><text class="pipe-t" x="603.0" y="167.4" text-anchor="middle">5. Strumento nodo</text><text class="pipe-m" x="603.0" y="187.4" text-anchor="middle">(mostra e modifica</text><text class="pipe-m" x="603.0" y="207.4" text-anchor="middle">i controlli)</text><path class="pipe-arr" d="M278.0 53.0H314.0" marker-end="url(#pa-liquify1)"/><path class="pipe-arr" d="M584.0 53.0H620.0" marker-end="url(#pa-liquify1)"/><path class="pipe-arr" d="M756.0 96.0V113.0H297.0V128.0" marker-end="url(#pa-liquify1)"/><path class="pipe-arr" d="M431.0 183.0H467.0" marker-end="url(#pa-liquify1)"/></svg>

### Passo 1: Creazione della forma

Seleziona l'icona dello strumento desiderato nella barra degli strumenti del modulo:
*   **Point**: Clicca sull'immagine per posizionare un singolo nodo. Tieni premuto `Ctrl` cliccando l'icona per aggiungere più punti senza dover selezionare di nuovo lo strumento; il tasto destro esce dalla modalità di creazione.
*   **Line / Curve**: Clicca una serie di punti per definire il percorso. Clicca con il tasto destro per terminare il disegno. Con `Ctrl` + clic sull'icona puoi creare più forme di seguito; il tasto destro esce dalla modalità di creazione.

### Passo 2: Modifica della distorsione

Dopo aver posizionato i nodi, puoi manipolarli direttamente sull'immagine:[^liquify-manual]
*   Trascina il **nodo centrale** per spostare l'intero punto.
*   Trascina la **maniglia sulla circonferenza** per modificare il **raggio** (l'area di effetto).
*   Trascina la **punta del vettore di forza** (la freccia) per definire direzione e intensità della distorsione.

### Passo 3: Piumatura (Feathering)

Per rendere la transizione della distorsione più naturale:
1.  Clicca al centro del cerchio del nodo per mostrare i controlli di piumatura.
2.  Vengono visualizzati due cerchi di controllo, modificabili indipendentemente.
3.  Trascinali per regolare come varia la forza dell'effetto. Di default la forza varia linearmente dallo 0% al 100% tra il centro e il raggio del punto.
4.  Un secondo clic al centro nasconde i controlli di piumatura, ma **non** riporta il punto alla modalità predefinita.[^liquify-manual]

## Parametri principali

### Modalità del punto (Point Modes)

Il vettore di forza di un punto può operare in tre diverse modalità. Per cambiarle, tieni premuto `Ctrl` e clicca sulla punta del vettore di forza.[^liquify-manual]

| Modalità | Descrizione | Comportamento |
|----------|-------------|---------------|
| **Linear** | Modalità predefinita. | Distorsione lineare all'interno del cerchio, partendo dal lato opposto al vettore e seguendo la sua direzione. |
| **Radial growing** | Espansione radiale. | L'effetto è radiale, partendo con una forza del 0% al centro e aumentando verso l'esterno. Indicata da un cerchio aggiuntivo con freccia rivolta verso l'esterno. |
| **Radial shrinking** | Contrazione radiale. | L'effetto è radiale, partendo con una forza del 100% al centro e diminuendo verso l'esterno. Indicata da un cerchio aggiuntivo con freccia rivolta verso l'interno. |

### Modalità di collegamento (Link Modes)

Disponibili per le curve e le linee, queste modalità controllano come i punti sono collegati tra loro, influenzando la pendenza della curva di Bézier tramite le maniglie di controllo. Tieni premuto `Ctrl` e clicca sul centro di un nodo per cambiare modalità.[^liquify-manual]

| Modalità | Simbolo | Descrizione |
|----------|---------|-------------|
| **Autosmooth** | Nessuno | Modalità predefinita. Le maniglie non sono mostrate; i controlli sono calcolati automaticamente per garantire una curva liscia. |
| **Cusp** | Triangolo | Le maniglie di controllo possono essere spostate indipendentemente. |
| **Smooth** | Diamante | Le maniglie garantiscono sempre una curva liscia. |
| **Symmetrical** | Quadrato | Le maniglie vengono spostate sempre insieme, mantenendo simmetrica la curva rispetto al nodo. |

### Gestione dei nodi

| Azione | Combinazione/Tasto |
|--------|-------------------|
| **Rimuovere un punto** | Tasto destro sul centro del nodo. |
| **Rimuovere un'intera linea/curva** | Tasto destro su un segmento. |
| **Aggiungere punto a linea/curva** | `Ctrl` + clic su un segmento. |
| **Rimuovere punto da linea/curva** | `Ctrl` + tasto destro sul centro del nodo. |
| **Cambiare segmento (Linea/Curva)** | `Ctrl` + `Alt` + clic sul segmento. |
| **Visualizza/Nascondi nodi** | Clicca sull'icona "Node tool" o tasto destro sull'immagine. |

### Impostazioni globali

| Parametro | Descrizione |
|-----------|-------------|
| **Warps and nodes count** | Campo informativo che mostra il numero di oggetti di distorsione (warps) e nodi attualmente in uso. |
| **Show guides** | Se attivato, mostra le guide compositive quando il modulo è attivo. Clicca l'icona a destra per configurare le proprietà delle guide.[^guides-manual] |

## Consigli

!!! tip "Usa istanze multiple per nodi complessi"
    Poiché il limite è di 100 nodi per istanza, per ritocchi che richiedono più nodi devi usare istanze aggiuntive del modulo.[^liquify-manual]

!!! tip "Interpolazione dei pixel"
    La qualità della distorsione dipende dall'impostazione "pixel interpolator (warp)" nelle preferenze di elaborazione. Le opzioni disponibili sono *bilinear*, *bicubic* e *lanczos2*. In generale, *bicubic* è l'opzione più sicura per la maggior parte dei casi ed è il valore predefinito.[^processing-manual]

!!! info "Lavorare con il crop attivo"
    Non è necessario disabilitare il modulo *crop* per usare liquify su pixel tagliati fuori: mentre liquify è attivo vedi l'immagine non ritagliata, con il rettangolo di crop come guida, e puoi spostare pixel da aree nascoste verso quelle visibili.[^liquify-manual][^v4.6-notes]

## Risorse

*   **Manuale Utente darktable - Liquify**: https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/liquify/#
*   **Preferenze di darktable - Processing**: https://docs.darktable.org/usermanual/development/en/preferences-settings/processing/
*   **Guide & Overlays**: https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/darkroom/guides-overlays/#

## Fonti

[^liquify-manual]: darktable user manual - liquify (https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/liquify/#)
[^processing-manual]: darktable user manual - processing (https://docs.darktable.org/usermanual/development/en/preferences-settings/processing/)
[^v4.6-notes]: Version 4.6.0 - darktable FR (https://darktable.fr/posts/2023/12/notes-version-4.6/)
[^v5.4-notes]: Version 5.4.0 - darktable FR (https://darktable.fr/posts/2025/12/notes-version-5.4.0/#)
[^guides-manual]: darktable user manual - guides & overlays (https://docs.darktable.org/usermanual/development/en/module-reference/utility-modules/darkroom/guides-overlays/#)
