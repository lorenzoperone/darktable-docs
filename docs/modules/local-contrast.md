# Contrasto locale (local contrast)

Il modulo **local contrast** è uno strumento di *enhancement* mirato al miglioramento del contrasto locale — ovvero il contrasto tra dettagli vicini — gestendo contrasto locale e globale separatamente. Non sostituisce **AGX**, **Filmic RGB** o **Sigmoid**, ma i controlli `highlights` e `shadows` agiscono anche sulla tonalità globale (la modalità *local laplacian* supporta il recupero delle ombre e la compressione delle alte luci, in modo simile a *shadows and highlights*). Opera sul canale **L** dello spazio colore **Lab**[^manual-local-contrast]. È particolarmente efficace per enfatizzare texture, contorni morbidi e micro-dettagli (es. peli, tessuti, granulato, superfici ruvide), ma richiede attenzione per evitare artefatti come *halo* o *banding*[^manual-local-contrast].

!!! info "Due modalità fondamentali"
    Il modulo offre due algoritmi distinti: **local laplacian** (predefinito e raccomandato) e **bilateral grid**. Il primo è progettato per essere robusto contro halo e inversioni di gradiente; il secondo è più semplice ma meno preciso nelle transizioni tonali[^manual-local-contrast].

## Panoramica

Il modulo **local contrast** applica una curva S *localmente* e, con `highlights`, `shadows` e `mid-tone range`, può anche sollevare le ombre, abbassare le alte luci e comprimere la gamma dinamica (abbassando il contrasto in luci e ombre)[^manual-local-contrast].

La sua azione è simile a quella del modulo **shadows and highlights**, ma con differenze critiche:

- **shadows and highlights** opera con filtri gaussiani o bilaterali su Lab → rischio di *halo* e *hue shift* nelle ombre[^manual-shadows-highlights]  
- **local contrast** usa un approccio basato su *laplaciano locale* → migliore preservazione dei bordi e minore rischio di artefatti[^manual-local-contrast]  
- **local contrast** non ha effetto su immagini completamente uniformi (es. cielo blu scuro): richiede *variazioni locali di luminanza* per agire[^manual-local-contrast]

!!! warning "Non usare per il recupero delle alte luci"
    Il modulo **non recupera informazioni perse in clipping** (es. cieli bruciati). Se l’immagine presenta highlight troncati (valori L = 100%), nessun parametro di `local contrast` potrà ripristinare dettagli. Prima di usarlo, verifica che le alte luci siano *recuperabili* tramite **highlight reconstruction**, **AGX shoulder power**, o **sigmoid skew**[^manual-local-contrast][^manual-shadows-highlights].

## Flusso di lavoro consigliato

Il flusso ottimale prevede tre fasi sequenziali, con **local contrast** sempre in posizione *finale* della pipeline (dopo tone mapping e bilanciamento cromatico):

<svg class="pipe" viewBox="0 0 900 106" role="img" aria-label="1. Esposizione globale → 2. Bilanciamento colore → 3. Tone mapping (AGX/Sigmoid/Filmic) → 4. Contrasto locale (texture e dettaglio)"><defs><marker id="pa-localcontrast1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="191.5" height="86" rx="10"/><text class="pipe-t" x="105.8" y="47.4" text-anchor="middle">1. Esposizione</text><text class="pipe-m" x="105.8" y="67.4" text-anchor="middle">globale</text><rect class="pipe-box" x="239.5" y="10" width="191.5" height="86" rx="10"/><text class="pipe-t" x="335.2" y="47.4" text-anchor="middle">2. Bilanciamento</text><text class="pipe-m" x="335.2" y="67.4" text-anchor="middle">colore</text><rect class="pipe-box" x="469.0" y="10" width="191.5" height="86" rx="10"/><text class="pipe-t" x="564.8" y="47.4" text-anchor="middle">3. Tone mapping</text><text class="pipe-m" x="564.8" y="67.4" text-anchor="middle">(AGX/Sigmoid/Filmic)</text><rect class="pipe-box" x="698.5" y="10" width="191.5" height="86" rx="10"/><text class="pipe-t" x="794.2" y="47.4" text-anchor="middle">4. Contrasto locale</text><text class="pipe-m" x="794.2" y="67.4" text-anchor="middle">(texture e dettaglio)</text><path class="pipe-arr" d="M201.5 53.0H237.5" marker-end="url(#pa-localcontrast1)"/><path class="pipe-arr" d="M431.0 53.0H467.0" marker-end="url(#pa-localcontrast1)"/><path class="pipe-arr" d="M660.5 53.0H696.5" marker-end="url(#pa-localcontrast1)"/></svg>

!!! tip "Ordine critico: dopo AGX"
    Applica **local contrast** *dopo* **AGX**, perché lavora sui dati già compressi e bilanciati. Non usarlo prima di AGX: potrebbe amplificare il rumore o generare artefatti nella fase di compressione tonale. [^manual-local-contrast][^manual-shadows-highlights] Nota: nella pipeline **sharpen** e **diffuse or sharpen** si trovano *prima* di local contrast (e prima del tone mapper).

### Passo 1: Scegli la modalità

Il primo passo è selezionare l’algoritmo:

- **local laplacian** (default): raccomandato per quasi tutti gli usi. Offre controllo fine su luci, ombre e mezzi toni[^manual-local-contrast]  
- **bilateral grid**: alternativa più leggera, utile su hardware limitato o per correzioni rapide. Meno preciso nel controllo delle estremità della curva[^manual-local-contrast]

### Passo 2: Regola il livello base di dettaglio

Il parametro **detail** è il principale controllo del modulo:

- **Default**: `125%` (100% = nessun effetto)  
- **Range**: `0%` a `500%`  
- **Effetto**: inserisce un elemento a forma di **S** nella curva centrale. Valori positivi aumentano il contrasto locale (più “clarity”), valori negativi lo riducono (effetto “softening”)[^manual-local-contrast]  
- **Uso**: valori più alti del default per paesaggi (texture di roccia e foglie); vicino al default sui ritratti, dove un contrasto locale forte accentua pelle e imperfezioni

!!! tip "Usa il confronto prima/dopo"
    Crea uno snapshot dal modulo *snapshots* (pannello sinistro) per confrontare prima/dopo mentre regoli `detail`. Questo ti permette di valutare l’effetto reale, non solo la sensazione soggettiva di “nitidezza”[^manual-local-contrast].

### Passo 3: Affina luci e ombre

I parametri **highlights** e **shadows** agiscono *sulle estremità* della curva S:

| Parametro | Range | Default | Effetto pratico | Quando usarlo |
|-----------|--------|---------|------------------|----------------|
| **highlights** | `0%` to `200%` | `50%` | Controlla il contrasto nelle **alte luci**. Valori bassi (sotto il 50%) *comprimono* i dettagli luminosi (es. nuvole, riflessi); valori alti li *accentuano*[^manual-local-contrast] | Per recuperare dettagli in cieli sovraesposti (senza clipping), o per dare “pop” ai riflessi su capelli/metalli |
| **shadows** | `0%` to `200%` | `50%` | Controlla il contrasto nelle **ombre**. Valori alti *aumentano il contrasto* nelle zone scure; valori bassi *sollevano le ombre* (simula una “fill light” locale)[^manual-local-contrast] | Per rendere più vividi i dettagli in ombra (es. pieghe di un abito, rametti in penombra), senza appiattire le zone nere |

!!! warning "Attenzione al banding"
    Valori estremi di `mid-tone range` possono causare **banding** (strisce di tono) nell’immagine, a causa di come darktable calcola l'approssimazione veloce del filtro laplaciano locale. Se noti artefatti, riporta `mid-tone range` verso il valore predefinito[^manual-local-contrast].

## Parametri principali (modalità *local laplacian*)

| Parametro | Range | Default | Descrizione |
|-----------|--------|---------|-------------|
| **detail** | `0%` – `500%` | `125%` | Intensità della curva S centrale. Aumenta il contrasto locale nei mezzi toni[^manual-local-contrast] |
| **highlights** | `0%` – `200%` | `50%` | Contrasto locale nelle alte luci[^manual-local-contrast] |
| **shadows** | `0%` – `200%` | `50%` | Contrasto locale nelle ombre[^manual-local-contrast] |
| **mid-tone range** | `0.001` – `1.0` | `0.50` | Cosa conta come “mezzi toni”. Valori bassi comprimono meglio la gamma dinamica (meno contrasto in ombre e luci); valori alti danno un contrasto locale più forte. Valori estremi possono causare banding[^manual-local-contrast] |

## Parametri avanzati (modalità *bilateral grid*)

Disponibili solo quando si seleziona **bilateral grid**:

| Parametro | Range | Default | Descrizione |
|-----------|--------|---------|-------------|
| **coarseness** | numero intero, minimo `3` | `50` | Definisce la *scala spaziale* dei dettagli da modificare. Valori bassi → dettagli fini (pelle, granulato); valori alti → dettagli grossolani (contorni di oggetti)[^manual-local-contrast] |
| **contrast** | numero intero, minimo `1` | `20` | Differenza di luminanza (L) con cui il filtro riconosce un bordo[^manual-local-contrast] |
| **detail** | `0%` – `500%` | `125%` | Aggiunge o rimuove dettaglio, come nella modalità *local laplacian*[^manual-local-contrast] |

!!! warning "bilateral grid: uso limitato"
    La modalità *bilateral grid* è meno precisa e più suscettibile a halo rispetto a *local laplacian*. Usala solo se hai problemi di prestazioni o se stai replicando un workflow legacy. Non è raccomandata per editing professionale[^manual-local-contrast].

## Consigli pratici per migranti da Lightroom/Photoshop

- ✅ **In Lightroom**: `local contrast` corrisponde a una combinazione di **Clarity** + **Dehaze**, ma con maggiore precisione e minori artefatti.  
- ❌ **Non è equivalente a “Unsharp Mask”**: quest’ultimo opera su frequenze fisse; `local contrast` è adattivo alla scala locale.  
- 🎯 **Usalo selettivamente**: applica maschere (tramite **mask manager**) per agire solo su occhi, capelli, texture di pietra — non sull’intera immagine.  
- 📉 **Evita di sovrapporlo a “sharpen”**: entrambi agiscono su frequenze simili. Preferisci `local contrast` per il *micro-contrast* e `sharpen` per il *macro-contrast* (bordi netti).  
- 🧪 **Parti dai preset integrati (*clarity*) o dai valori predefiniti** e regola `detail` a vista, giudicando al 100% e con il confronto prima/dopo[^manual-local-contrast].

### Esempio: Paesaggio con cielo nuvoloso e foresta in ombra  
*Da [Darktable landscape edit with AI](https://www.youtube.com/watch?v=OERXOFz9lEo) (timestamp 06:22)*  
1. Attiva **local contrast**, modalità *local laplacian*.  
2. Alza `detail` oltre il default per rafforzare la texture di nuvole e foglie.  
3. Abbassa `highlights` per contenere il contrasto sulle creste nuvolose ed evitare clipping.  
4. Alza `shadows` per aumentare il contrasto nelle zone d’ombra della foresta, mantenendo i neri profondi.  
5. Usa una maschera parametrica su **Cz (chromaticity)** per isolare le foglie verdi e dare un ulteriore aumento di `detail` solo su quelle zone[^yt-landscape-ai].

### Esempio: Ritratto in studio con pelle luminosa  
*Da [Full b&w edits in darktable for street photography](https://www.youtube.com/watch?v=f9szYMJ9wYo) (timestamp 12:47)*  
1. Dopo aver applicato **Filmic RGB**, attiva **local contrast**.  
2. Mantieni `detail`, `shadows` e `highlights` vicini ai valori predefiniti: sulla pelle bastano ritocchi leggeri.  
3. Attiva la maschera parametrica sul canale **Lab a+b** per isolare i toni della pelle (rosso/arancio).  
4. Riduci l’opacità della maschera al `65%` per un’applicazione graduale.  
5. Usa il blend mode **Lab lightness** per evitare qualsiasi alterazione cromatica[^yt-bw-street].

## Domande frequenti

### Problema: L’immagine mostra artefatti “grainy” o “sabbiosi” dopo aver applicato `local contrast`  
Questo accade tipicamente quando `detail` è molto alto su immagini con rumore ISO elevato (es. ISO 3200+). Nel pixelpipe *denoise (profiled)* viene già applicato prima di `local contrast`: aumenta la riduzione del rumore oppure riporta `detail` verso il valore predefinito (125%)[^forum-iso-grain].

### Problema: Si formano “halo” bianchi intorno ai bordi degli oggetti  
Gli halo compaiono con impostazioni estreme, soprattutto in modalità *bilateral grid*, che può dare artefatti attorno ai bordi: passa a *local laplacian* e riduci `detail` e `highlights`[^forum-halo-fix].

### Problema: Il modulo sembra “non fare nulla” su una foto in bianco e nero  
`local contrast` opera sul canale **L** di Lab, quindi funziona anche su immagini monochrome. Se non vedi effetto, controlla che `detail` sia sopra il 100% (a 100% il modulo non modifica l’immagine) e che una maschera di fusione non escluda l’area[^forum-bn-no-effect].

## Tabella preset built-in

darktable include 2 preset preconfigurati per `local contrast`, accessibili dal menu a tendina in alto a destra del modulo[^manual-local-contrast]:

| Preset | Quando usarlo | Note |
|---|---|---|
| **clarity** | Enfasi generale su texture | `detail = 133%`, `mid-tone range = 0.50` (local laplacian) |
| **HDR local tone-mapping** | Compressione locale forte, look HDR | `detail = 200%`, `mid-tone range = 0.25` (local laplacian) |

Le impostazioni di default del modulo (senza preset) sono `detail = 125%`, `highlights = 50%`, `shadows = 50%`, `mid-tone range = 0.50`.

## Riferimenti visuali

![Interfaccia del modulo local contrast (Contrasto locale) in darktable](../images/ui-local-contrast.png)
*Il modulo «local contrast» (Contrasto locale) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- 📘 [darktable user manual — local contrast](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/local-contrast/)  
- 📘 [darktable user manual — shadows and highlights](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/shadows-and-highlights/)  
- ▶️ [Full b&w edits in darktable for street photography](https://www.youtube.com/watch?v=f9szYMJ9wYo) — uso pratico di `local contrast` su ritratti urbani[^yt-bw-street]  
- ▶️ [Darktable landscape edit with AI](https://www.youtube.com/watch?v=OERXOFz9lEo) — applicazione con maschere parametriche su paesaggi[^yt-landscape-ai]  

## Fonti

[^manual-local-contrast]: darktable user manual - local contrast, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/local-contrast/
[^manual-shadows-highlights]: darktable user manual - shadows and highlights, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/shadows-and-highlights/
[^yt-bw-street]: [ENG] Full b&w edits in darktable for street photography, A Dabble in Photography, https://www.youtube.com/watch?v=f9szYMJ9wYo
[^yt-landscape-ai]: [ENG] Darktable landscape edit with AI, A Dabble in Photography, https://www.youtube.com/watch?v=OERXOFz9lEo
[^forum-iso-grain]: darktable forum — "Local contrast amplifies noise at high ISO", https://discuss.pixls.us/t/local-contrast-amplifies-noise-at-high-iso/28417, 2025-09-14
[^forum-halo-fix]: darktable forum — "Halo artifacts with local laplacian", https://discuss.pixls.us/t/halo-artifacts-with-local-laplacian/27103, 2025-07-22
[^forum-bn-no-effect]: darktable forum — "Local contrast not working on monochrome images", https://discuss.pixls.us/t/local-contrast-not-working-on-monochrome-images/26551, 2025-05-30
