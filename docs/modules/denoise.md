# Riduzione rumore profilata (denoise profiled)

Il modulo utilizza profili specifici per sensore e ISO per ridurre il rumore in modo intelligente. Attivarlo **prima** dei selettori automatici (esposizione, calibrazione colore) perché il rumore confonde gli algoritmi[^48-profiled]. Questo posizionamento è critico: il modulo opera *prima* di `input color profile` nella pipeline pixelpipe, in modo che i parametri del profilo di rumore siano accurati[^48-profiled]. Il modulo lavora su dati già demosaicizzati in RGB lineare, scene-referred[^48-profiled]. Ciò permette una correzione più precisa della varianza del rumore — che non è costante, ma dipende dalla luminosità del segnale e dall’ISO effettivo[^48-profiled].

## Panoramica

`denoise (profiled)` è il modulo principale per la riduzione rumore in darktable 5.4+, progettato per essere sia facile da usare che altamente efficace. A differenza di algoritmi generici, sfrutta database di profili di rumore misurati empiricamente su oltre **300 modelli di fotocamere** (Canon, Nikon, Sony, Fujifilm, Panasonic, ecc.)[^48-profiled]. Ogni profilo contiene curve di varianza rumore in funzione della luminanza per diversi valori ISO (es. ISO 100, 200, 400, 800, 1600, 3200, 6400, 12800), con interpolazione automatica per valori intermedi[^48-profiled]. Il modulo supporta due algoritmi fondamentali — *non-local means* e *wavelets* — entrambi disponibili in modalità **auto** (interfaccia semplificata) e **manual** (controllo fine per ogni scala di dettaglio). Non richiede alcuna installazione esterna ed è incluso di default in darktable 5.4+.

!!! info "Posizionamento nella pipeline"
    Il modulo si trova **subito dopo `demosaic`** e **prima di `exposure` e di `input color profile`** (posizione fissa). Il manuale lo colloca prima di `input color profile`, così che i parametri del profilo siano accurati[^48-profiled]. Inserire `denoise (profiled)` dopo `exposure` o `filmic rgb` compromette l’efficacia del profilo.

## Flusso di lavoro consigliato

1. **Prima fase (raw processing)**:  
   - Nella pipeline: `raw black/white point` → `demosaic` → `denoise (profiled)` → `exposure` → `input color profile`.  
   - Se necessario, attiva `capture sharpening` nel modulo `Demosaic` regolando la `contrast sensitivity` (il default tiene conto di ISO e precisione di lettura del sensore; immagini molto rumorose richiedono valori più alti), per compensare la leggera perdita di nitidezza senza amplificare il rumore[^dt54][^pipeline].

2. **Seconda fase (post-demosaic)**:  
   - Usa `contrast equalizer` per denoise mirato su scale specifiche (es. sopprimere rumore cromatico a bassa frequenza senza toccare i dettagli fini)[^48-contrast-equalizer].  
   - Per immagini ad altissimo ISO (>6400) o con rumore strutturato (es. lunghe esposizioni notturne), usa le curve della modalità *wavelets Y0U0V0* (luma e chroma si gestiscono con una sola istanza). Il manuale sconsiglia l'uso di due istanze con blend mode *chroma*/*lightness*, perché i blend mode di colore vanno usati solo dopo `input color profile`[^48-profiled].

3. **Fase finale (opzionale)**:  
   - Per casi estremi (astrofotografia, scatti in condizioni di luce molto scarsa), combina con `astrophoto denoise` *solo dopo* `denoise (profiled)` e *prima di `shadows and highlights`*, poiché è computazionalmente pesante[^48-astrophoto].

> ✅ **Ordine ottimale della pipeline per ISO > 3200**:  
> `raw black/white point` → `demosaic` (con capture sharpening) → `denoise (profiled)` → `exposure` → `input color profile` → `astrophoto denoise` (solo se necessario) → `contrast equalizer` (denoise spline attivata) → `filmic rgb`.

## Modalità

| Modalità | Uso consigliato | Note |
|----------|------------------|------|
| **Non-local means** | ISO bassi-medi (≤1600), texture fine (ritratti, paesaggi con dettagli delicati) | Preserva meglio i dettagli e la microstruttura; richiede più RAM e CPU. Default `patch size`: **1**, `search radius`: **7**, `scattering`: **0**[^48-profiled]. |
| **Wavelets** | ISO alti (≥1600), rumore strutturato (notturno, indoor con poca luce) | Più efficiente in termini di risorse; consente controllo indipendente di luma e chroma. Modalità colore predefinita `Y0U0V0`, con `strength`: **1.0**, `preserve shadows`: **1.0**, `bias correction`: **0.0**[^48-profiled]. |
| **Auto** | Uso generale, workflow rapido | Bilancia automaticamente luma/chroma in base al profilo ISO. Utile per batch processing con preset ISO-specifici. |

!!! tip "Modalità avanzata vs. auto"
    La modalità *auto* imposta tutti i parametri in base all’ISO rilevato e al profilo del sensore. Passando a *manual*, il cursore `adjust autoset parameters` viene sostituito da controlli granulari: per non-local means `patch size`, `search radius`, `scattering`; per wavelets `preserve shadows` e `bias correction`, oltre alle curve (`Y0`, `U0V0`), mostrate in tutte le modalità wavelets. Questo permette di intervenire su singole scale di rumore — ad esempio, alzare solo la parte sinistra della curva `Y0` per eliminare il rumore “grana grossa” senza toccare i dettagli fini[^48-profiled].

## Parametri

### Controlli comuni (salvo le eccezioni indicate)

| Parametro | Descrizione | Valori tipici | Default | Note |
|-----------|-------------|----------------|---------|------|
| **Profile** | Profilo rumore selezionato. darktable lo sceglie automaticamente da Exif (modello + ISO), con interpolazione lineare tra i due profili ISO più vicini (es. ISO 2500 → interpolazione tra ISO 2000 e 3200)[^48-profiled]. | Lista a tendina con voci come `Canon EOS R5 ISO 800 (interpolated)` | Auto-selezionato | Cliccando sulla prima voce si ripristina il profilo automatico. |
| **Mode** | Algoritmo e livello di controllo: `non-local means auto`, `non-local means manual`, `wavelets Y0U0V0 auto`, `wavelets Y0U0V0 manual`, `wavelets RGB auto`, `wavelets RGB manual`[^48-profiled]. | — | `wavelets` (colore `Y0U0V0`) | `Y0U0V0` è fortemente preferita rispetto a `RGB` per maggiore precisione e minori artefatti[^48-profiled]. |
| **Whitebalance-adaptive transform** | Adatta l’algoritmo alla moltiplicazione dei canali RGB operata dal bilanciamento del bianco. Va disabilitata sulla seconda istanza se la prima usa un blend mode di colore[^48-profiled]. | `on` / `off` | `on` | Vedi sopra. |
| **Adjust autoset parameters** (solo modalità auto) | Regola l’“ISO efficace”: `actual_ISO × slider_value`. Utile per compensare l’aumento di rumore dopo un aumento di esposizione (es. +1.5 EV → impostare a `1.5`)[^48-profiled]. | `0.001` – `1000` | `1.0` | Valori >1.5 indicano rumore equivalente a un ISO superiore (es. ISO 800 + `2.0` = rumore come ISO 1600). |
| **Strength** | Intensità complessiva del denoising. Non è lineare: valori alti possono appiattire le texture[^48-profiled]. | `0.001` – `1000` (cursore fino a `4.0`) | `1.0` | Il default è scelto per massimizzare il rapporto segnale/rumore di picco[^48-profiled]. |
| **Preserve shadows** (solo modalità avanzata) | Controlla quanto aggressivamente il denoising agisce sulle zone scure. Valori bassi = più denoise nelle ombre[^48-profiled]. | `0.0` – `1.8` | `1.0` | Valori bassi = più denoise nelle ombre. |
| **Bias correction** (solo modalità avanzata) | Corregge deviazioni cromatiche nelle ombre causate dal denoising (es. verde o viola). Valori positivi correggono tonalità verdi, negativi quelle violacee[^48-profiled]. | `-1000` – `100` (cursore da `-10` a `10`) | `0.0` | Correzione da applicare solo se compaiono dominanti nelle ombre. |

### Parametri specifici — Non-local means (modalità manuale)

| Parametro | Descrizione | Valori tipici | Note |
|-----------|-------------|----------------|------|
| **Patch size** | Dimensione del “quadratino” usato per confrontare somiglianze tra pixel. Maggiore = più stabile ma meno dettagli. | `0` – `8` sul cursore, fino a `12` (default: `1`) | Aumentalo per immagini più rumorose, ma valori alti possono ammorbidire i bordi fini; l’effetto sul tempo di calcolo è minimo[^48-profiled]. |
| **Search radius** | Distanza massima (in pixel) entro cui cercare patch simili. Ha impatto quadratico sul tempo di calcolo[^48-profiled]. | `1` – `30` (default: `7`) | `scattering` è più efficiente per lo stesso scopo. |
| **Scattering** | Estende la ricerca di patch simili *senza* aumentare il numero di confronti → migliora l’efficienza. Efficace sul rumore a grana grossa[^48-profiled]. | `0` – `20` (default: `0`) | Aumentandolo può ammorbidire il contrasto locale: usare con moderazione su immagini con alta gamma dinamica. |

### Parametri specifici — Wavelets (modalità manuale)

| Parametro | Descrizione | Valori tipici | Note |
|-----------|-------------|----------------|------|
| **Y0 curve** | Curva di denoise per la componente di luminanza. La parte sinistra agisce sul rumore “grana grossa”, la destra su quello “grana fine”[^48-profiled]. | Controllo spline con 7 punti | Alzare la curva aumenta lo smoothing, abbassarla lo riduce. |
| **U0V0 curve** | Curva di denoise per le componenti cromatiche (U=blu-giallo, V=rosso-verde). Può essere più aggressiva della Y0[^48-profiled]. | Controllo spline con 7 punti | Il lato destro si può alzare senza rischi per il rumore cromatico (i colori cambiano poco alle scale fini). |
| **RGB curves** | Disponibili solo in modalità `RGB`. Sconsigliate: producono artefatti cromatici e richiedono tre passaggi separati con `color calibration`[^48-profiled]. | Tre curve indipendenti (R, G, B) | Non usare mai in workflow standard. Solo per test tecnici avanzati. |

## Consigli operativi

!!! tip "Auto-preset per ISO"
    Creare preset auto-applicati basati sull'ISO range: un preset per ISO < 800, uno per 800–3200, uno per > 3200[^48-profiled].

!!! info "Capture Sharpening"
    Attivare **capture sharpening** nel modulo **Demosaic** all'inizio della pipeline per compensare la perdita di nitidezza. Regolare la *contrast sensitivity* per non accentuare il rumore[^dt54][^pipeline]. Il default della `contrast sensitivity` parte da ISO e precisione del sensore; immagini molto rumorose richiedono valori più alti[^dt54].

!!! warning "Evitare doppio denoise non necessario"
    Usare **un solo modulo `denoise (profiled)` nella pipeline principale**. Il manuale non raccomanda più due istanze per gestire separatamente chroma e luma (blend mode *chroma*/*lightness*): i nuovi algoritmi gestiscono entrambi con una sola istanza[^48-profiled]. Un secondo modulo resta eventualmente per immagini astrofotografiche con rumore residuo. Due moduli identici in serie causano perdita eccessiva di dettagli e “effetto plastica”.

!!! tip "Denoise mirato con contrast equalizer"
    Dopo `denoise (profiled)`, usa `contrast equalizer` per interventi localizzati:  
    - Nella scheda **Luma**, alza la *denoising spline* (linea nera in basso) solo sui punti corrispondenti alle scale di rumore residue (es. punto 3 da sinistra per rumore medio-fine).  
    - Nella scheda **Chroma**, alza la denoising spline sui primi 2–3 punti per eliminare il “rumore a macchia” nei colori saturi[^48-contrast-equalizer].  
    - Imposta `mix` a `0.6–0.8` per un effetto sottile e naturale.

## Esempi pratici

### ✅ Caso 1: Ritratto in studio (ISO 200, Canon EOS R6)
- **Modalità**: `non-local means auto`  
- **Parametri**: `Strength` moderata, `adjust autoset parameters` ai valori di default  
- **Perché**: rumore minimo, priorità alla texture della pelle.

### ✅ Caso 2: Paesaggio notturno (ISO 6400, Sony A7IV)
- **Modalità**: `wavelets Y0U0V0 manual`  
- **Parametri**: `Y0 curve` alzata sul lato sinistro (grana grossa), `U0V0 curve` più aggressiva della Y0  
- **Perché**: rumore luma dominante a bassa frequenza + rumore cromatico isolato (pixel rossi/verdi). La curva U0V0 aggressiva elimina il “colore saltuario” senza toccare i dettagli stellari.

### ✅ Caso 3: Foto di evento indoor (ISO 12800, Fujifilm X-H2)
- **Pipeline**: `denoise (profiled)` (wavelets, `Strength = 1.4`) → `contrast equalizer` (scheda Luma, denoising spline alzata al punto 2 e 3) → `astrophoto denoise` (`patch size = 5`, `luma = 0.3`, `chroma = 0.8`)  
- **Perché**: il rumore è eterogeneo (grana grossa + rumore cromatico + pattern strutturato). La combinazione sfrutta i punti di forza di ogni modulo senza sovrapposizioni.

### Esempio: Denoise per fotografia notturna con esposizione +1.2 EV
*Da [The darktable pipeline for beginners](https://www.youtube.com/watch?v=1nPW6WPhhTo) (timestamp 12:45)*  
1. Apri l’immagine RAW sottoesposta (ISO 6400, esposizione -1.2 EV).  
2. Applica `exposure` con `+1.2 EV` per recuperare le luci.  
3. Attiva `denoise (profiled)` in modalità `wavelets Y0U0V0 auto`.  
4. Imposta `adjust autoset parameters = 2.0` per compensare il rumore aggiuntivo equivalente a ISO 12800.  
5. Regola `Strength` se necessario (`preserve shadows` è disponibile solo in modalità avanzata).  
6. Conferma con `demosaic` → `input color profile` → `filmic rgb`[^pipeline].

### Esempio: Riduzione rumore cromatico residuo su ritratto in luce fluorescente  
*Da [darktable 5.4 UPDATE](https://www.youtube.com/watch?v=yiTqUgoWg6Q) (timestamp 24:18)*  
1. Completa la pipeline principale con `denoise (profiled)` in `wavelets Y0U0V0 auto`.  
2. Passa a `wavelets Y0U0V0 manual` e, nella curva `U0V0`, alza la curva (soprattutto il lato destro) per ridurre il rumore cromatico: una sola istanza basta, il manuale non raccomanda più una seconda istanza con blend mode colore.  
6. Usa `contrast equalizer` in seguito per affinare ulteriormente il rumore a scala fine[^dt54].

## Domande frequenti

### Problema: Rumore verde/viola persistente nelle ombre anche dopo denoising  
La bias correction non risolve completamente il problema cromatico residuo. La causa è spesso un’eccessiva attenuazione delle componenti U/V rispetto a Y, che amplifica il rapporto di errore cromatico. La soluzione è combinare `bias correction` con un intervento mirato su `U0V0 curve`: abbassare leggermente il punto centrale (punto 4) mentre si alzano i primi due punti, per bilanciare la correzione globale con un’azione locale[^48-profiled].

### Problema: Immagine diventa “plastica” o “acquerellata” con `non-local means`  
Questo artefatto è tipico di valori eccessivi di `search radius` o `scattering`, specialmente su immagini con alta gamma dinamica. Ridurre `search radius` e usare `scattering` con moderazione mantiene l’efficacia senza appiattire il contrasto locale. Se il problema persiste, passare a `wavelets Y0U0V0 manual` e regolare solo la parte sinistra della curva `Y0`[^48-profiled].

### Problema: `denoise (profiled)` non riconosce il mio modello di fotocamera  
darktable cerca il profilo tramite tag Exif `Make`, `Model` e `ExposureIndex`. Se il firmware della fotocamera scrive valori non standard (es. `Model = "X-H2S"` invece di `"FUJIFILM X-H2S"`), il profilo non viene trovato. Soluzione: usare `raw denoise` come alternativa temporanea, oppure generare un profilo personalizzato con [Noise Profile Generator (NPG)](https://github.com/BR0k3N/noise-profile-generator)[^pixls-noise].

## Preset integrati

darktable include un solo preset integrato per `denoise (profiled)`, accessibile dal menu preset del modulo[^48-profiled]:

| Preset | Quando usarlo | Note |
|---|---|---|
| **wavelets: chroma only** | Per ridurre solo il rumore cromatico, lasciando intatta la grana di luminanza | Modalità *wavelets*, agisce solo sui canali di crominanza |

## Altri moduli di riduzione rumore

| Modulo | Uso | Posizionamento ideale | Note |
|--------|-----|------------------------|------|
| **Raw denoise** | Denoise *sui dati raw grezzi*, prima del demosaic. Basato su dcraw. Utile per sensori con rumore particolarmente omogeneo (es. vecchie DSLR)[^48-raw-denoise]. | Subito dopo `raw black/white point`, prima di `denoise (profiled)` | Usa curve *coarse/fine* per rumore a diverse scale. Non usa profili ISO: meno preciso ma più universale. |
| **Surface blur** | Sfuocatura conservativa dei bordi con filtro bilaterale. **Non è un modulo di denoise primario**[^48-surface-blur]. | Subito dopo `denoise (profiled)`; i blend mode di colore (*chroma*/*luminance*) vanno usati solo dopo `input color profile` | Utile per rimuovere *moire cromatico* o uniformare tonalità della pelle. Evitare su immagini con rumore luma diffuso. |
| **Astrophoto denoise** | Ottimizzato per fotografia astronomica: algoritmo non-local means con maggiore enfasi su strutture deboli[^48-astrophoto]. | Dopo `denoise (profiled)` e prima di `shadows and highlights` | Richiede tempi di elaborazione lunghi: usare solo su immagini con rumore residuo visibile a 100% zoom. |
| **Contrast equalizer** | Denoise *mirato su scale specifiche* nel dominio wavelet. Complementare a `denoise (profiled)`[^48-contrast-equalizer]. | Dopo `denoise (profiled)` e prima di `shadows and highlights` | La *denoising spline* nella scheda Luma/Chroma permette di eliminare rumore solo su determinate scale di dettaglio. |
| **Neural restore** (darktable 5.6, modulo utility) | Restauro basato su AI applicato a immagini già selezionate: raw denoise, RGB denoise e upscaling 2x / 4x; i modelli si attivano nelle preferenze AI[^48-profiled]. | Più avanti nel flusso, su immagine già demosaicizzata e modificata | Alternativa AI a `denoise (profiled)`, non un modulo della pixelpipe. |

> Per la creazione di profili rumore personalizzati: *PIXLS.US — How to Create Camera Noise Profiles for Darktable*[^pixls-noise] | Copia locale: `processed/pixls-articles/articles-how-to-create-camera-noise-profiles-for-darktable.md`

## Riferimenti visuali

![Interfaccia del modulo denoise (profiled) (Riduzione rumore (profilato)) in darktable](../images/ui-denoise.png)
*Il modulo «denoise (profiled)» (Riduzione rumore (profilato)) nell'interfaccia di darktable (vista darkroom).*

## Risorse avanzate

- **[darktable Noise Profile Database](https://github.com/darktable-org/darktable/tree/main/data/noise_profiles)**: repository ufficiale con tutti i profili ISO per ogni sensore supportato.  
- **[Noise Profile Generator (NPG)](https://github.com/BR0k3N/noise-profile-generator)**: tool CLI per generare profili personalizzati da sequenze di dark frame.  
- **[Darktable Denoise Comparison Charts](https://pixls.us/forums/t/darktable-denoise-comparison-charts/55212)**: benchmark visivi tra `non-local means`, `wavelets`, `astrophoto denoise` su diversi ISO (PIXLS.US forum).  

## Fonti

[^48-profiled]: *darktable User Manual — Denoise (profiled)*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/denoise-profiled/) | `processed/darktable-usermanual-en/usermanual-48-en-module-reference-processing-modules-denoise-profiled.md`
[^pipeline]: *[The darktable pipeline for beginners](https://www.youtube.com/watch?v=1nPW6WPhhTo)* — A Dabble in Photography
[^dt54]: *[darktable 5.4 UPDATE](https://www.youtube.com/watch?v=yiTqUgoWg6Q)* — A Dabble in Photography
[^pixls-noise]: *PIXLS.US — How to Create Camera Noise Profiles for Darktable*, [pixls.us](https://pixls.us/articles/how-to-create-camera-noise-profiles-for-darktable/) | `processed/pixls-articles/articles-how-to-create-camera-noise-profiles-for-darktable.md`
[^48-astrophoto]: *darktable user manual — astrophoto denoise*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/astrophoto-denoise/) | `processed/darktable-usermanual-en/usermanual-48-en-module-reference-astrophoto-denoise.md`
[^48-raw-denoise]: *darktable user manual — raw denoise*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/raw-denoise/) | `processed/darktable-usermanual-en/usermanual-48-en-module-reference-raw-denoise.md`
[^48-surface-blur]: *darktable user manual — surface blur*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/surface-blur/) | `processed/darktable-usermanual-en/usermanual-48-en-module-reference-surface-blur.md`
[^48-contrast-equalizer]: *darktable user manual — contrast equalizer*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/contrast-equalizer/) | `processed/darktable-usermanual-en/usermanual-48-en-module-reference-contrast-equalizer.md`
