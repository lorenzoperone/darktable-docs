# Vignettatura (vignetting)

Il modulo **vignetting** applica un effetto di attenuazione della luminosità e saturazione lungo i bordi dell’immagine, con forma geometrica controllabile (circolare, ellittica o quadrata). È uno strumento *non fisico*: non corregge vignettatura ottica reale, ma ne simula o accentua l’effetto per fini compositivi — ad esempio per guidare l’occhio verso il centro o creare un look cinematografico[^vignetting-manual].  

!!! warning "Non usare per correzione ottica"
    Per la **correzione automatica della vignettatura causata dall’obiettivo**, usa invece il modulo **lens correction**, che sfrutta profili Lensfun o metadati embedded. Il modulo `vignetting` è progettato esclusivamente per effetti artistici[^vignetting-manual].

## Panoramica

Il modulo opera in due modi distinti:

1. **Effetto artistico**: attenuazione controllata di luminosità e saturazione su una forma geometrica centrata, regolabile in posizione, forma e gradiente.
2. **Controllo visivo**: un controllo grafico sovrapposto all'immagine (compare quando il modulo ha il focus) che permette di modificare molti parametri e mostra l’estensione e la forma dell’effetto direttamente sull’immagine[^vignetting-manual].

`vignetting` offre un controllo rapido e intuitivo per effetti globali e, come molti moduli, supporta il blending con maschere disegnate e parametriche (il sorgente 5.6.2 dichiara `IOP_FLAGS_SUPPORTS_BLENDING`): puoi quindi limitare l'effetto a una zona, per esempio vignettatura solo sul cielo, anche con `exposure` + maschera ellittica + `color balance rgb` [^vignetting-manual].

## Flusso di lavoro consigliato

Il flusso tipico prevede tre fasi sequenziali, da eseguire *dopo* le correzioni tecniche fondamentali (demosaic, lens correction, exposure, white balance)[^process-manual]:

<svg class="pipe" viewBox="0 0 900 106" role="img" aria-label="1. Correzioni tecniche (obiettivo, esposizione) → 2. Vignettatura (effetto artistico) → 3. Affinamento cromatico (bilanciamento colore RGB)"><defs><marker id="pa-vignetting1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="144.0" y="47.4" text-anchor="middle">1. Correzioni tecniche</text><text class="pipe-m" x="144.0" y="67.4" text-anchor="middle">(obiettivo, esposizione)</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">2. Vignettatura</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">(effetto artistico)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Affinamento cromatico</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">(bilanciamento colore RGB)</text><path class="pipe-arr" d="M278.0 53.0H314.0" marker-end="url(#pa-vignetting1)"/><path class="pipe-arr" d="M584.0 53.0H620.0" marker-end="url(#pa-vignetting1)"/></svg>

### Passo 1: Usa il controllo grafico sull'immagine

Quando il modulo ha il focus, sull'immagine compare un controllo grafico che mostra la forma e l’estensione della vignetta e permette di modificare molti dei parametri direttamente. Questo ti permette di regolare i parametri con precisione visiva, senza dover zoomare o indovinare[^vignetting-manual].

### Passo 2: Regola forma e centro

- `shape` ha default **1.00**.
- Usa `horizontal center` e `vertical center` per spostare il centro della vignetta.
- Abilita `automatic ratio` per far sì che la vignetta diventi ellittica in proporzione al rapporto d’aspetto dell’immagine (es. 16:9 → ellisse orizzontale)[^vignetting-manual].

### Passo 3: Controlla intensità e transizione

- `fall-off radius`: definisce quanto è estesa la zona di transizione.  
  **Range**: 0%–200% | **Default**: 50% (raggio esterno = raggio interno + fall-off radius)  
  Valori bassi creano un bordo netto; valori alti producono un degradato più morbido[^vignetting-manual].
- `fall-off start`: raggio dell'area centrale della vignetta (percentuale della dimensione maggiore dell'immagine).  
  **Range**: 0%–200% | **Default**: 80%  
  Aumentando questo valore si allarga l’area centrale non influenzata[^vignetting-manual].

!!! tip "Regola prima il raggio, poi l’intensità"
    Modifica `fall-off radius` e `fall-off start` *prima* di toccare `brightness` o `saturation`. Così ottieni un controllo preciso sulla geometria prima di decidere quanto scurire o desaturare[^vignetting-manual].

## Parametri principali

| Parametro | Range | Default | Descrizione |
|-----------|--------|---------|-------------|
| **brightness** | -1.00 – +1.00 | -0.50 | Intensità della variazione di luminosità: negativo = scurisce i bordi, positivo = illumina i bordi[^vignetting-manual]. |
| **saturation** | -1.00 – +1.00 | -0.50 | Variazione di saturazione nella zona vignettata: negativo = desatura, positivo = sovrassatura[^vignetting-manual]. |
| **fall-off start** | 0% – 200% | 80% | Raggio interno (percentuale della dimensione maggiore dell'immagine)[^vignetting-manual]. |
| **fall-off radius** | 0% – 200% | 50% | Estensione della transizione tra zona centrale e bordi[^vignetting-manual]. |
| **horizontal center** | -1.00 – +1.00 | 0.00 | Spostamento orizzontale del centro della vignetta (normalizzato)[^vignetting-manual]. |
| **vertical center** | -1.00 – +1.00 | 0.00 | Spostamento verticale del centro della vignetta (normalizzato)[^vignetting-manual]. |
| **shape** | 0.00 – 5.00 | 1.00 | Forma della vignetta[^vignetting-manual]. |
| **automatic ratio** | on/off | off | Adatta automaticamente il rapporto larghezza/altezza alla proporzione dell’immagine[^vignetting-manual]. |
| **width/height ratio** | 0.00 – 2.00 | 1.00 | Rapporto manuale larghezza/altezza (0–1 = larghezza/altezza, 1–2 = altezza/larghezza + 1) (attivo solo se `automatic ratio` è disattivato)[^vignetting-manual]. |
| **dithering** | off / 8-bit output / 16-bit output | off | Attiva rumore casuale per ridurre artefatti di *banding* nei gradienti. Il manuale raccomanda però di usare i moduli *dither* o *posterize* al suo posto[^vignetting-manual]. |

## Gestione degli artefatti e best practice

Il modulo `vignetting` è noto per generare artefatti di *banding* (strisce di tonalità uniforme) in certe condizioni[^vignetting-manual].

!!! warning "Banding: usa dither o posterize"
    Se osservi bande visibili dopo aver applicato la vignetta, il manuale consiglia di attivare il modulo **dither** o **posterize** (il cursore `dithering` interno è sconsigliato in favore di questi moduli)[^vignetting-manual].

Inoltre, il manuale ufficiale avverte esplicitamente:
> *"Questo modulo può produrre risultati innaturali e va usato con cautela. Invece, usa il modulo `exposure` con una maschera ellittica a grande transizione e, se necessario, `color balance rgb` con la stessa maschera per ridurre la saturazione ai bordi."*[^vignetting-manual]

Questo consiglio è particolarmente valido per:
- ritratti (per evitare occhi o pelle “schiacciati” ai bordi),
- paesaggi con cieli (per preservare la gradazione naturale),
- immagini ad alto contrasto (dove `vignetting` potrebbe amplificare il clipping).

## Alternative avanzate

Per un controllo più preciso e integrato nella pipeline scene-referred, considera queste alternative:

- **`exposure` + maschera ellittica**: crea una vignetta con transizione morbida e regolabile, e puoi applicare modifiche separate a luminosità e saturazione tramite `color balance rgb`[^vignetting-manual].
- **`lens correction` → manual vignette correction**: utile quando i profili automatici non coprono il tuo obiettivo. Offre `strength`, `radius` e `steepness`, con preview integrata[^lens-correction-manual].
- **`soften` + maschera globale**: per un effetto “glow” soft e atmosferico, non basato su attenuazione geometrica[^soften-video].

Nessuno di questi sostituisce `vignetting` per la semplicità di utilizzo, ma tutti offrono maggiore flessibilità e minor rischio di artefatti.

### Esempio: Workflow cinematico con vignettatura marcata  
*Da [The Dragan effect in darktable](https://www.youtube.com/watch?v=EuvG0lh8OB8) (timestamp 4:12)*  
1. Imposta `brightness = -0.85` per un forte scurimento dei bordi.  
2. Imposta `saturation = -0.35` per desaturare leggermente la zona vignettata.  
3. Regola `fall-off start = 35%` e `fall-off radius = 22%` per ottenere un bordo ben definito ma non artificiale.  
4. Disattiva `automatic ratio` e regola `width/height ratio` per adattare la forma al formato desiderato.  
5. Se compare banding nel nero profondo, usa il modulo `dither` o `posterize`[^dragon-video].

### Esempio: Vignettatura per ritratto con controllo visivo  
*Da [Darktable first steps EP05](https://www.youtube.com/watch?v=sgW4oOtLeNs) (timestamp 12:47)*  
1. Premi `M` per attivare la maschera sovrapposta.  
2. Sposta `horizontal center = -0.12` e `vertical center = +0.08` per centrare la vignetta sugli occhi del soggetto.  
3. Imposta `shape = 0.92` per rendere la forma leggermente più quadrata e contenere meglio i capelli laterali.  
4. Usa `fall-off radius = 68%` per una transizione molto morbida, evitando “tagli” netti sulla pelle.  
5. Applica `brightness = -0.40` e `saturation = -0.12` per enfatizzare lo sguardo senza appiattire i tratti[^first-steps-video].

## Domande frequenti

### Problema: La vignetta appare troppo “dura” anche con `fall-off radius` alto  
Questo accade spesso su immagini con alta risoluzione e basso rumore. Il problema è legato all’interpolazione lineare del gradiente in spazio RGB non lineare. La soluzione è usare il modulo `dither` o `posterize`, oppure passare a `exposure` + maschera ellittica con bordo sfumato per un controllo più robusto[^vignetting-manual].

### Problema: La vignetta non si allinea al centro dell’immagine dopo rotazione o ritaglio  
Il modulo `vignetting` opera sul frame originale *prima* delle trasformazioni geometriche (crop, rotate, perspective). Per allineare la vignetta al nuovo centro, devi compensare manualmente `horizontal center` e `vertical center` in base allo spostamento del centro geometrico dopo il ritaglio — ad esempio, se hai ritagliato 10% a sinistra, imposta `horizontal center = +0.10`[^process-manual].

### Problema: L’effetto sembra “innaturale” su paesaggi con cielo omogeneo  
Il manuale raccomanda esplicitamente di evitare `vignetting` in questi casi e di usare invece `exposure` con maschera ellittica a grande transizione e, se necessario, `color balance rgb` con la stessa maschera per ridurre la saturazione ai bordi[^vignetting-manual].

## Preset integrati

darktable include un solo preset integrato per `vignetting`, accessibile dal menu preset del modulo:

| Preset | Quando usarlo | Note |
|---|---|---|
| **lomo** | Look da fotocamera giocattolo (Lomo) | `fall-off start = 40%`, `fall-off radius = 100%`, `brightness = -1.00`, `saturation = +0.50` |

!!! example "Confronta: trascina il cursore"
    --8<-- "snippets/compare-vignette.md"

## Riferimenti visuali

![Interfaccia del modulo vignetting (Vignettatura) in darktable](../images/ui-vignetting.png)
*Il modulo «vignetting» (Vignettatura) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- 📘 [darktable user manual — vignetting](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/vignetting/) [^vignetting-manual]  
- 📘 [darktable user manual — lens correction](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/lens-correction/) [^lens-correction-manual]  
- 🎥 [The Dragan effect in darktable](https://www.youtube.com/watch?v=EuvG0lh8OB8) — uso pratico di `vignetting` in workflow creativi [^dragon-video]  
- 🎥 [Darktable first steps EP05](https://www.youtube.com/watch?v=sgW4oOtLeNs) — confronto tra `vignetting`, `exposure` e maschere [^first-steps-video]  
- 📘 [darktable user manual — process](https://docs.darktable.org/usermanual/development/en/overview/workflow/process/) — contesto della pipeline scene-referred [^process-manual]  

## Fonti

[^vignetting-manual]: darktable user manual - vignetting — https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/vignetting/
[^lens-correction-manual]: darktable user manual - lens correction — https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/lens-correction/
[^dragon-video]: [ENG] The Dragan effect in darktable — https://www.youtube.com/watch?v=EuvG0lh8OB8
[^first-steps-video]: [ENG] Darktable first steps EP05 — https://www.youtube.com/watch?v=sgW4oOtLeNs
[^process-manual]: darktable user manual - process — https://docs.darktable.org/usermanual/development/en/overview/workflow/process/
[^soften-video]: [ENG] Darktable soften module tutorial — https://www.youtube.com/watch?v=JxYzKqXwFQc
