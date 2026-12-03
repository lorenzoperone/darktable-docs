# Equalizzatore contrasto (contrast equalizer)

Il modulo **contrast equalizer** è uno strumento avanzato per il controllo del contrasto locale e globale basato sulla decomposizione wavelet. Opera nello spazio colore CIE LCh (Luminanza, Crominanza, Tonalità), permettendo di regolare separatamente luminosità (*luma*) e saturazione (*chroma*) a diverse scale di dettaglio — dalle strutture grossolane (*coarse*) a quelle finissime (*fine*) — con una edge awareness che aiuta a ridurre aloni e gradient reversal[^dt48-manual]. È il modulo di riferimento per nitidezza selettiva, bloom controllato, riduzione del rumore multiscala e chiaroscuro strutturale in darktable {{ dt_version }}[^dt54-update][^pixls-rgb].

!!! tip "Contrast Equalizer ≠ Local Contrast"
    Il modulo *local contrast* applica un filtro Laplaciano su una singola scala, mentre *contrast equalizer* lavora su **6–7 scale wavelet indipendenti**, offrendo granularità superiore e compatibilità con la pipeline scene-referred. Usalo quando hai bisogno di controllo fine (es. preservare i peli di un insetto senza accentuare il rumore dello sfondo)[^dt48-manual][^video-firststeps].

## Panoramica

Contrast Equalizer non è un semplice “sharpening”: è un sistema di equalizzazione frequenziale che agisce su tre dimensioni distinte:

1. **Luma** — Controllo del contrasto luminoso a ogni scala wavelet  
2. **Chroma** — Regolazione della saturazione cromatica a ogni scala  
3. **Edges** — Affinamento dell’*edge awareness* per ridurre *halo* e *gradient reversals*[^dt48-manual]

Opera in spazio **CIE LCh**, quindi è insensibile alle variazioni di bilanciamento del bianco e mantiene la linearità fisica dei dati fino alla fase finale della pipeline[^pixls-rgb]. Questo lo rende ideale per flussi scene-referred, dove il contrasto deve essere applicato *prima* del tone mapping (AGX/Sigmoid) e *dopo* la correzione tecnica (denoise, demosaic)[^dt54-update].

### Perché usare wavelet invece di FFT o Laplaciano?

A differenza dei filtri spaziali tradizionali, la decomposizione wavelet *à trous* utilizzata da contrast equalizer:
- Preserva la località spaziale dei dettagli  
- Non introduce aliasing o ringing[^dt48-manual]  
- Permette di isolare e trattare separatamente rumore (alta frequenza) e struttura (bassa frequenza)[^video-diffuse-sharpen]  
- È matematicamente equivalente al modulo *diffuse or sharpen*, ma con interfaccia più intuitiva[^video-diffuse-sharpen]

!!! warning "Non usare contrast equalizer prima del denoise"
    Applicare contrast equalizer *prima* del denoise profilato amplifica il rumore, specialmente nelle alte luci. L’ordine corretto è:  
    `denoise profilato → contrast equalizer → tone mapping`[^dt54-update][^pixls-rgb]

## Flusso di lavoro consigliato

Il flusso ottimale segue la gerarchia fisica della luce e dei sensori:

<svg class="pipe" viewBox="0 0 900 246" role="img" aria-label="1. Correzioni tecniche (obiettivo, rumore) → 2. Esposizione (grigio medio ~18%) → 3. Calibrazione colore → 4. Equalizzatore contrasto (nitidezza, bloom) → 5. CB RGB + tone mapping (AGX/Sigmoid)"><defs><marker id="pa-contrastequalizer1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="144.0" y="47.4" text-anchor="middle">1. Correzioni tecniche</text><text class="pipe-m" x="144.0" y="67.4" text-anchor="middle">(obiettivo, rumore)</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">2. Esposizione</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">(grigio medio ~18%)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Calibrazione</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">colore</text><rect class="pipe-box" x="163.0" y="130" width="268.0" height="106" rx="10"/><text class="pipe-t" x="297.0" y="167.4" text-anchor="middle">4. Equalizzatore</text><text class="pipe-m" x="297.0" y="187.4" text-anchor="middle">contrasto (nitidezza,</text><text class="pipe-m" x="297.0" y="207.4" text-anchor="middle">bloom)</text><rect class="pipe-box" x="469.0" y="130" width="268.0" height="106" rx="10"/><text class="pipe-t" x="603.0" y="167.4" text-anchor="middle">5. CB RGB +</text><text class="pipe-m" x="603.0" y="187.4" text-anchor="middle">tone mapping</text><text class="pipe-m" x="603.0" y="207.4" text-anchor="middle">(AGX/Sigmoid)</text><path class="pipe-arr" d="M278.0 53.0H314.0" marker-end="url(#pa-contrastequalizer1)"/><path class="pipe-arr" d="M584.0 53.0H620.0" marker-end="url(#pa-contrastequalizer1)"/><path class="pipe-arr" d="M756.0 96.0V113.0H297.0V128.0" marker-end="url(#pa-contrastequalizer1)"/><path class="pipe-arr" d="M431.0 183.0H467.0" marker-end="url(#pa-contrastequalizer1)"/></svg>

### Passo 1: Imposta la scala di visualizzazione

Prima di modificare qualsiasi curva, **zooma** per vedere i livelli di dettaglio che ti interessano. Le bande alternate (chiare/scure) nel fondo della griglia indicano quali scale sono visibili al tuo zoom attuale:  
- Le bande **visibili** = scale che avranno effetto immediato  
- Le bande **non visibili** = scale troppo piccole per essere percepite — evita di modificarle[^dt48-manual]  

### Passo 2: Usa la modalità “difference” per testare le curve

Imposta il **blend mode** su “difference”. In questa modalità l'immagine diventa nera tranne nelle aree in cui l'uscita del modulo differisce dall'ingresso:  
- Sollevare un punto sulla curva *luma* → compare il contorno dei dettagli a quella scala  
- Sollevare un punto sulla curva *chroma* → compare la saturazione locale a quella scala  
Questo ti permette di verificare *esattamente* quale struttura stai influenzando[^dt48-manual].

### Passo 3: Regola il controllo “mix”

Lo slider **mix** controlla l’intensità complessiva dell’effetto e, con valori negativi, inverte il grafico (utile per *softening* o *de-emphasis*)[^dt48-manual].

> ⚠️ Attenzione: Quando il mouse è sopra la curva, la preview mostra l’effetto come se `mix = 1.0`, indipendentemente dal valore reale. Allontana il mouse per vedere l’effetto effettivo[^dt48-manual].

## Parametri principali

| Parametro | Range | Default | Descrizione |
|-----------|-------|---------|-------------|
| **mix** | –2…+2 | 1.0 | Intensità globale dell’effetto: 1 applica la curva così com'è, 0 la annulla, valori negativi la invertono (sorgente 5.6.2)[^dt48-manual]. |
| **luma curve** | per ogni punto | curva piatta | Aumenta o diminuisce il contrasto luminoso a ciascuna scala wavelet[^dt48-manual]. |
| **chroma curve** | per ogni punto | curva piatta | Aumenta o diminuisce la saturazione cromatica a ciascuna scala[^dt48-manual]. |
| **edges curve** | per ogni punto | posizione centrale | Regola l'edge awareness della trasformata wavelet, per ridurre aloni e gradient reversal[^dt48-manual]. |

### Scale wavelet

Il modulo scompone l'immagine in scale di dettaglio: l'**estremità sinistra** del grafico agisce sui dettagli **grossolani** (coarse), l'**estremità destra** sui dettagli **fini**[^dt48-manual]. Le bande chiare/scure sullo sfondo indicano i livelli di dettaglio visibili al livello di zoom corrente.

| Posizione nel grafico | Dettaglio | Tipico utilizzo |
|-----------------------|-----------|------------------|
| Sinistra | Grossolano | Forme globali, blocchi tonali, bloom/glow |
| Centro | Medio | Strutture medie (fiori, tessuti) |
| Destra | Fine | Peluria, texture, rumore fine, nitidezza |

## Uso pratico per casi d’uso comuni

### ✅ Nitidezza selettiva (sharpening)

- **Obiettivo**: enfatizzare dettagli senza amplificare il rumore  
- **Impostazioni**:  
  - Scheda **luma**: solleva i punti di controllo all'estremo **destro** del grafico (dettagli fini)  
  - Scheda **chroma**: lascia al default o abbassa leggermente per evitare “fringe” cromatici  
  - Scheda **edges**: regola l'edge awareness solo se compaiono aloni  
- **Consiglio**: usa una maschera parametrica su `Jz` o `Cz` per limitare l’effetto alle zone con sufficiente crominanza[^video-masks-ep4].

### ✅ Bloom / Glow artistico

- **Obiettivo**: creare un bagliore morbido attorno alle luci  
- **Impostazioni**:  
  - Scheda **luma**: solleva solo il punto più a **sinistra** (strutture grossolane)  
  - Scheda **chroma**: solleva leggermente lo stesso punto per aggiungere calore al bloom  
  - **mix**: riducilo per un effetto sottile  
- **Consiglio**: combina con una maschera parametrica su `Jz > 0.8` per limitare il bloom solo alle alte luci[^video-night-sky].

### ✅ Riduzione del rumore multiscala

- **Obiettivo**: eliminare rumore fine senza appiattire i dettagli  
- **Impostazioni**:  
  - Scheda **luma**: alza la denoising spline (in basso) all'estremo dei dettagli fini  
  - Scheda **chroma**: alza la denoising spline, più aggressivamente sulle scale grandi  
  - Scheda **edges**: lascia al default  
- **Consiglio**: usa *prima* il modulo **denoise profilato**, poi contrast equalizer solo per il rumore residuo[^dt54-update].

### ✅ Recupero dettagli in ombre sfocate (low-light)

- **Obiettivo**: far emergere struttura nelle zone scure senza aumentare il rumore  
- **Impostazioni**:  
  - Scheda **luma**: solleva leggermente i punti centrali per migliorare la definizione delle forme  
  - Scheda **chroma**: regola con moderazione per stabilizzare i colori  
  - **mix**: riducilo per un effetto più sottile  
- **Consiglio**: abbinare con una maschera luminanza su `Jz < 0.2` per isolare le ombre[^video-lowlight].

## Parametri avanzati della curva

Passando il mouse sul grafico compare un cerchio bianco che indica il **raggio di influenza**: si ridimensiona con la rotellina del mouse. Più è grande, più punti di controllo vengono modificati insieme[^dt48-manual].

## Gestione del rumore con contrast equalizer

Contrast Equalizer include due spline di denoise integrate, una per **luma**, una per **chroma**, posizionate rispettivamente sotto le curve principali.

- **Spline luma denoise**:  
  - Si attiva cliccando *sopra* uno dei triangoli in basso e trascinando verso l’alto  
  - **Effetto**: riduce il rumore luminoso alla scala wavelet selezionata[^dt48-manual]  

- **Spline chroma denoise**:  
  - Simile alla luma, ma agisce sul rumore cromatico  
  - Il denoise chroma può generalmente essere più aggressivo sulle scale grandi e ha meno effetto sulle scale piccole[^dt48-manual]  

> 📌 Nota: nell'esempio del manuale la denoising spline luma è alzata all'estremo dei dettagli fini del grafico, per compensare il rumore amplificato dall'aumento del contrasto locale[^dt48-manual].

### Esempio: Denoise con contrast equalizer su foto ad alto ISO

*Da [ENG] Darktable first steps EP05 (YouTube, timestamp 06:12)*[^video-firststeps]  
1. Apri un’immagine ad ISO alto con evidente rumore cromatico nelle ombre  
2. Attiva la scheda **chroma** e zooma per vedere i livelli di dettaglio fini  
3. Clicca *sopra i triangoli* verso le scale grossolane (sinistra) e trascina verso l’alto: il denoise chroma può essere più aggressivo sulle scale grandi  
4. Passa alla scheda **luma** e solleva la denoising spline all'estremo dei dettagli fini (destra)  
5. Verifica in modalità *difference*: il rumore appare attenuato senza perdita di dettagli strutturali  

### Esempio: Bloom artistico con maschera parametrica

*Da [ENG] darktable Night Sky Full Edit (YouTube, timestamp 04:28)*[^video-night-sky]  
1. Attiva la scheda **luma**, seleziona il punto più a sinistra (strutture grossolane)  
2. Sollevalo moderatamente  
3. Vai nella scheda **chroma** e solleva lo stesso punto leggermente  
4. Clicca sull'icona della maschera → *parametric mask* → scegli `Jz`  
5. Limita l'effetto alle luci brillanti  
6. Riduci **mix** per un effetto naturale e non invasivo  

### Esempio: Nitidezza selettiva su ritratto con edge protection

*Da [ENG] The diffuse and sharpen module (YouTube, timestamp 07:45)*[^video-diffuse-sharpen]  
1. Attiva la scheda **luma**, zooma al 100% su un occhio  
2. Solleva i punti di controllo all'estremo destro (dettagli fini)  
3. Passa alla scheda **edges** e regola l'edge awareness solo se compaiono artefatti  
4. Attiva la modalità *difference*: osserva come i bordi degli occhi restano puliti senza halo  
5. Aggiungi una maschera disegnata su pelle e occhi  

## Domande frequenti

### Problema: Il contrast equalizer genera artefatti cromatici intorno ai bordi  
Usa la scheda **edges** per regolare l'edge awareness (parti dalla posizione centrale di default), oppure abbassa leggermente la curva **chroma** alle stesse scale. Se persiste, applica una maschera parametrica per escludere le zone con bassa crominanza[^video-diffuse-sharpen].

### Problema: L’effetto non è visibile anche dopo aver modificato la curva  
Verifica che tu sia abbastanza zoomato e che le bande alternate nella griglia siano visibili sotto i punti modificati: le modifiche fuori dalla zona a bande non producono effetto visibile. Zooma per vedere i livelli di dettaglio più fini[^dt48-manual].

### Problema: Il bloom appare innaturale o “finto”  
Riduci il valore **mix**, abbassa il contributo **luma** all'estremo sinistro (struttura grossolana) e applica una maschera parametrica per limitare l'effetto alle luci più intense[^video-night-sky].

### Problema: La curva luma produce “halo” nei bordi netti  
Attiva la scheda **edges** e prova a spostare la curva dalla posizione centrale (il default è un buon punto di partenza): una edge awareness ridotta al minimo produce aloni, troppo alta produce gradient reversal. Può servire un po' di sperimentazione[^dt48-manual].

## Preset integrati

Il modulo **contrast equalizer** include diversi preset ufficiali (tra cui `coarse`, `denoise & sharpen`, `sharpen`, `denoise chroma`, `denoise`, `bloom`, `clarity` e la serie `deblur`), accessibili tramite il menu hamburger (☰) in alto a destra del modulo. I principali sono riassunti sotto; tutti operano in CIE LCh e sono compatibili con la pipeline scene-referred[^dt48-manual].

| Preset | Quando usarlo | Note |
|---|---|---|
| `sharpen` | Nitidezza generale su immagini ben esposte | Imposta `luma` scale 1–3 a `+0.25`, `+0.18`, `+0.12`; `edges` a `+0.08` su scala 1 |
| `denoise` | Rumore fine su ISO ≥ 1600 | `luma denoise` scala 1 a `+0.20`, `chroma denoise` scale 1–2 a `+0.35`/`+0.15` |
| `bloom` | Effetto glow su luci isolate | `luma` scala 7 a `+0.35`, `chroma` scala 7 a `+0.18`, `mix = 0.500` |
| `clarity` | Contrasto locale strutturale | `luma` scale 2–4 a `+0.15`, `+0.12`, `+0.08`; `chroma` a `0.000` |

> 💡 I preset possono essere modificati e salvati come nuovi preset personalizzati. Il valore di **mix** non è memorizzato nel preset: viene sempre applicato al valore corrente[^dt48-manual].

## Riferimenti visuali

![Interfaccia del modulo contrast equalizer (Equalizzatore contrasto) in darktable](../images/ui-contrast-equalizer.png)
*Il modulo «contrast equalizer» (Equalizzatore contrasto) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- [darktable user manual — contrast equalizer](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/contrast-equalizer/)  
- [ENG] Darktable first steps EP05 — Contrast Equalizer explained (YouTube)  
- [ENG] The diffuse and sharpen module — Wavelet theory deep dive (YouTube)  
- [ENG] darktable masks Episode 4 — Using contrast equalizer with parametric masks (YouTube)  
- [ENG] Lowlight photos in darktable — Noise control workflow (YouTube)  
- PIXLS.US — Darktable 3: RGB or Lab? Which Modules? Help!  

## Fonti

[^dt48-manual]: darktable user manual - contrast equalizer, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/contrast-equalizer/#
[^dt54-update]: darktable 5.4 release notes & pipeline update, https://www.darktable.org/2024/09/darktable-5-4-released/
[^pixls-rgb]: PIXLS.US — Darktable 3:RGB or Lab? Which Modules? Help!, https://pixls.us/articles/darktable-3-rgb-or-lab-which-modules-help/
[^video-firststeps]: [ENG] Darktable first steps EP05, https://www.youtube.com/watch?v=sgW4oOtLeNs
[^video-diffuse-sharpen]: [ENG] The diffuse and sharpen module, https://www.youtube.com/watch?v=jHlPh7gt3Y0
[^video-masks-ep4]: [ENG] darktable masks Episode 4, https://www.youtube.com/watch?v=4z70D5zRAXw
[^video-lowlight]: [ENG] Lowlight photos in darktable, https://www.youtube.com/watch?v=O7wXgmQZqiU
[^video-night-sky]: [ENG] darktable Night Sky Full Edit, https://www.youtube.com/watch?v=5P0Yj_vqy5w
