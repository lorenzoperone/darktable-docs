# Riduzione rumore profilata (denoise profiled)

Il modulo utilizza profili specifici per sensore e ISO per ridurre il rumore in modo intelligente. Nella pixelpipe il modulo sta *prima* di `input color profile`, in modo che i parametri del profilo di rumore siano accurati[^48-profiled]. Il modulo lavora su dati già demosaicizzati in RGB lineare, scene-referred[^48-profiled]. Ciò permette una correzione più precisa della varianza del rumore — che non è costante, ma dipende dalla luminosità del segnale e dall’ISO effettivo[^48-profiled].

## Panoramica

`denoise (profiled)` è un modulo di riduzione rumore facile da usare e molto efficace, adattato ai profili di rumore di un'ampia gamma di sensori: darktable ha profili per oltre **300 modelli di fotocamere** dei principali produttori[^48-profiled]. Molti algoritmi assumono che la varianza del rumore sia indipendente dalla luminosità del segnale; profilando il sensore a diversi ISO si può invece livellare il rumore in modo più uniforme[^48-profiled]. Il profilo misura la varianza del rumore a diverse luminosità per diversi valori ISO; per un ISO intermedio le impostazioni sono interpolate tra i due set di dati più vicini[^48-profiled]. Il modulo supporta due algoritmi fondamentali — *non-local means* e *wavelets* — entrambi disponibili in modalità **auto** (interfaccia semplificata) e **manual** (controllo fine per ogni scala di dettaglio).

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
   - Per casi estremi (astrofotografia, scatti in condizioni di luce molto scarsa), puoi aggiungere [astrophoto denoise](astrophoto-denoise.md) se resta rumore dopo `denoise (profiled)`. Lavora in Lab display-referred, quindi sta dopo il tone mapper, ed è computazionalmente pesante: il manuale consiglia di attivarlo tardi nel flusso[^48-astrophoto].

> ✅ **Sequenza nella pipeline per immagini rumorose**:  
> `raw black/white point` → `demosaic` (con capture sharpening) → `denoise (profiled)` → `exposure` → `input color profile` → … → `contrast equalizer` (denoise spline attivata) → tone mapper → `astrophoto denoise` (solo se necessario).
>
> Questa è la sequenza dei moduli nella pixelpipe, non l'ordine in cui li attivi.

## Modalità

| Algoritmo | Caratteristiche | Note |
|----------|------------------|------|
| **Non-local means** | Lavora nel dominio spaziale, come astrophoto denoise | Il manuale lo definisce piuttosto oneroso in risorse. Default `patch size`: **1**, `search radius`: **7**, `scattering`: **0**[^48-profiled]. |
| **Wavelets** (default) | Lavora nel dominio wavelet: permette di regolare la forza in base alla grossezza del rumore | Meno oneroso di non-local means; con la modalità colore `Y0U0V0` si controllano separatamente luma e chroma. Modalità colore predefinita `Y0U0V0`, con `strength`: **1.0**, `preserve shadows`: **1.0**, `bias correction`: **0.0**[^48-profiled]. |

!!! tip "Interfaccia auto o manual"
    Ciascun algoritmo ha un'interfaccia semplificata (*auto*) e una completa (*manual*), scelta con il controllo *mode*. In *auto* i parametri si ricavano dall’ISO rilevato e dal profilo del sensore. Passando a *manual*, il cursore `adjust autoset parameters` viene sostituito da controlli granulari: per non-local means `patch size`, `search radius`, `scattering`; per wavelets `preserve shadows` e `bias correction`, oltre alle curve (`Y0`, `U0V0`), mostrate in tutte le modalità wavelets. Questo permette di intervenire su singole scale di rumore — ad esempio, alzare solo la parte sinistra della curva `Y0` per eliminare il rumore “grana grossa” senza toccare i dettagli fini[^48-profiled].

## Parametri

### Controlli comuni (salvo le eccezioni indicate)

| Parametro | Descrizione | Valori tipici | Default | Note |
|-----------|-------------|----------------|---------|------|
| **Profile** | Profilo rumore selezionato. darktable lo sceglie automaticamente da Exif (modello + ISO), con interpolazione lineare tra i due profili ISO più vicini (es. ISO 2500 → interpolazione tra ISO 2000 e 3200)[^48-profiled]. | Lista a tendina con voci come `Canon EOS R5 ISO 800 (interpolated)` | Auto-selezionato | Cliccando sulla prima voce si ripristina il profilo automatico. |
| **Mode** | Algoritmo e livello di controllo: `non-local means auto`, `non-local means manual`, `wavelets Y0U0V0 auto`, `wavelets Y0U0V0 manual`, `wavelets RGB auto`, `wavelets RGB manual`[^48-profiled]. | — | `wavelets` (colore `Y0U0V0`) | `Y0U0V0` è fortemente preferita rispetto a `RGB` per maggiore precisione e minori artefatti[^48-profiled]. |
| **Whitebalance-adaptive transform** | Adatta l’algoritmo alla moltiplicazione dei canali RGB operata dal bilanciamento del bianco. Va disabilitata sulla seconda istanza se la prima usa un blend mode di colore[^48-profiled]. | `on` / `off` | `on` | Vedi sopra. |
| **Adjust autoset parameters** (solo modalità auto) | Regola l’“ISO efficace”: `actual_ISO × slider_value`. Utile per compensare l’aumento di rumore dopo un aumento di esposizione[^48-profiled]. | `0.001` – `1000` | `1.0` | È un fattore moltiplicativo, non un valore in EV: con ISO 800 e valore `2.0` il rumore è trattato come a ISO 1600. |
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
    - Regola `mix` per dosare l'effetto.

## Esempi d'uso

Sono indicazioni qualitative ricavate dal manuale, non ricette: regola a occhio sull'immagine.

- **Poco rumore** (ISO basso): lascia l'interfaccia *auto* ai valori predefiniti. Il valore di *strength* è scelto per massimizzare il rapporto segnale/rumore di picco; il resto è questione di gusto tra meno rumore e più dettaglio fine[^48-profiled].
- **Immagine sottoesposta recuperata con `exposure`**: il rumore aumenta come se avessi scattato a un ISO più alto. In modalità *auto* alza *adjust autoset parameters*: l'ISO effettivo è l'ISO reale moltiplicato per il valore del cursore (un fattore, non un valore in EV: +1 EV corrisponde a un fattore 2)[^48-profiled].
- **Rumore di colore su pixel isolati**: in modalità wavelets `Y0U0V0` manual puoi alzare il lato destro della curva *chroma*, perché alle scale fini i colori cambiano poco[^48-profiled].
- **Rifinitura per scala**: dopo `denoise (profiled)` puoi usare la *denoising spline* del [contrast equalizer](contrast-equalizer.md) solo sulle scale con rumore residuo.

## Domande frequenti

### L'immagine diventa «plastica» o «acquerellata»

Succede quando la riduzione è eccessiva: il manuale descrive *strength* come un compromesso tra poco rumore e dettaglio fine. Con non-local means, *search radius* alto e *scattering* alto possono inoltre ammorbidire il contrasto locale; il manuale raccomanda *scattering* rispetto a *search radius*, che ha un costo di calcolo molto maggiore[^48-profiled]. In modalità wavelets puoi abbassare la curva nelle scale da preservare.

### Compaiono dominanti verdi o viola nelle ombre

Usa *bias correction* (modalità avanzata): aumenta il valore se le ombre scure sono troppo verdi, diminuiscilo se sono troppo viola[^48-profiled]. Anche *preserve shadows* incide sull'intensità del denoise nelle ombre.

### Il modulo non trova il profilo della mia fotocamera

darktable ricava modello e ISO dai dati Exif del raw e cerca il profilo corrispondente nel suo database. Per un modello non supportato si può generare un profilo di rumore personalizzato e, come chiede il manuale, condividerlo con gli sviluppatori[^48-profiled][^pixls-noise].

## Preset integrati

darktable include un solo preset integrato per `denoise (profiled)`, accessibile dal menu preset del modulo[^48-profiled]:

| Preset | Quando usarlo | Note |
|---|---|---|
| **wavelets: chroma only** | Per ridurre solo il rumore cromatico, lasciando intatta la grana di luminanza | Modalità *wavelets*, agisce solo sui canali di crominanza |

## Altri moduli di riduzione rumore

| Modulo | Uso | Posizionamento ideale | Note |
|--------|-----|------------------------|------|
| **Raw denoise** | Denoise *sui dati raw grezzi*, prima del demosaic. Basato su dcraw.[^48-raw-denoise]. | Prima del demosaic | Modulo portato da dcraw; non usa i profili di rumore per sensore e ISO. |
| **Surface blur** | Sfuocatura che preserva i bordi, non un modulo di denoise primario[^48-surface-blur]. | — | Per il rumore usa prima `denoise (profiled)`. |
| **Astrophoto denoise** | Rimozione di rumore di tipo Poisson adatta all'astrofotografia, con algoritmo non-local means[^48-astrophoto]. Vedi la [pagina dedicata](astrophoto-denoise.md). | Dopo il tone mapper (lavora in Lab display-referred) | Rallenta molto la pixelpipe: il manuale consiglia di attivarlo tardi nel flusso. |
| **Contrast equalizer** | Denoise *mirato su scale specifiche* nel dominio wavelet. Complementare a `denoise (profiled)`[^48-contrast-equalizer]. | Dopo `denoise (profiled)` | La *denoising spline* nella scheda Luma/Chroma permette di eliminare rumore solo su determinate scale di dettaglio. |
| **Neural restore** (darktable 5.6, modulo utility) | Restauro basato su AI applicato a immagini già selezionate: raw denoise, RGB denoise e upscaling 2x / 4x; i modelli si attivano nelle preferenze AI[^48-profiled]. | Più avanti nel flusso, su immagine già demosaicizzata e modificata | Alternativa AI a `denoise (profiled)`, non un modulo della pixelpipe. |


## Riferimenti visuali

![Interfaccia del modulo denoise (profiled) (Riduzione rumore (profilato)) in darktable](../images/ui-denoise.png)
*Il modulo «denoise (profiled)» (Riduzione rumore (profilato)) nell'interfaccia di darktable (vista darkroom).*

## Risorse avanzate

- **[darktable Noise Profile Database](https://github.com/darktable-org/darktable/tree/main/data/noise_profiles)**: repository ufficiale con tutti i profili ISO per ogni sensore supportato.  

## Fonti

[^48-profiled]: *darktable User Manual — Denoise (profiled)*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/denoise-profiled/)
[^pipeline]: *[The darktable pipeline for beginners](https://www.youtube.com/watch?v=1nPW6WPhhTo)* — A Dabble in Photography
[^dt54]: *[darktable 5.4 UPDATE](https://www.youtube.com/watch?v=yiTqUgoWg6Q)* — A Dabble in Photography
[^pixls-noise]: *PIXLS.US — How to Create Camera Noise Profiles for Darktable*, [pixls.us](https://pixls.us/articles/how-to-create-camera-noise-profiles-for-darktable/)
[^48-astrophoto]: *darktable user manual — astrophoto denoise*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/astrophoto-denoise/)
[^48-raw-denoise]: *darktable user manual — raw denoise*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/raw-denoise/)
[^48-surface-blur]: *darktable user manual — surface blur*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/surface-blur/)
[^48-contrast-equalizer]: *darktable user manual — contrast equalizer*, [docs.darktable.org](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/contrast-equalizer/)
