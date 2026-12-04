# Preferenze: elaborazione e OpenCL/GPU

La configurazione delle preferenze di elaborazione e dell'accelerazione hardware in darktable è fondamentale per garantire un flusso di lavoro fluido e sfruttare appieno la potenza del proprio sistema. Questa sezione copre la gestione della pipeline (scene-referred vs display-referred), l'allocazione delle risorse (CPU/RAM), l'accelerazione OpenCL per i moduli classici e l'accelerazione GPU dedicata per le funzionalità di Intelligenza Artificiale (AI).[^mem-perf][^pixelpipe]

!!! info "Dove trovare queste impostazioni"
    Tutte le impostazioni descritte si trovano nel menu principale sotto **Preferences** (Preferenze), principalmente nelle sezioni **Processing** (Elaborazione) e **AI**.

## Panoramica

Le preferenze di elaborazione in darktable controllano tre strati distinti di performance e logica:

1.  **Logica della Pipeline**: Definisce se l'immagine viene elaborata mantenendo i dati lineari (scene-referred) o compressi (display-referred). Questo controlla l'ordine dei moduli e le impostazioni predefinite.[^pixelpipe]
2.  **Gestione Risorse (CPU/Memoria)**: Decide quanta RAM e quanta memoria della GPU sono allocate a darktable. Un'allocazione insufficiente costringe il software a usare il "tiling" (elaborazione a tile), che è più lento.[^mem-perf]
3.  **Accelerazione Hardware**:
    *   **OpenCL**: Accelerazione generale per i moduli di elaborazione standard (es. denoise, diffuse, sharpen).[^activate-opencl]
    *   **AI (ONNX Runtime)**: Accelerazione specifica per moduli neurali come *Neural Restore* (denoise, upscale), richiedente librerie aggiuntive.[^gpu-accel]

## Flusso di lavoro consigliato

Per configurare correttamente darktable, segui questo ordine logico:

<svg class="pipe" viewBox="0 0 900 106" role="img" aria-label="1. Flusso di lavoro (scene-referred) → 2. Risorse di sistema (RAM/GPU) → 3. Attiva OpenCL → 4. Accelerazione AI (opzionale)"><defs><marker id="pa-processing1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="191.5" height="86" rx="10"/><text class="pipe-t" x="105.8" y="47.4" text-anchor="middle">1. Flusso di lavoro</text><text class="pipe-m" x="105.8" y="67.4" text-anchor="middle">(scene-referred)</text><rect class="pipe-box" x="239.5" y="10" width="191.5" height="86" rx="10"/><text class="pipe-t" x="335.2" y="47.4" text-anchor="middle">2. Risorse di sistema</text><text class="pipe-m" x="335.2" y="67.4" text-anchor="middle">(RAM/GPU)</text><rect class="pipe-box" x="469.0" y="10" width="191.5" height="86" rx="10"/><text class="pipe-t" x="564.8" y="57.4" text-anchor="middle">3. Attiva OpenCL</text><rect class="pipe-box" x="698.5" y="10" width="191.5" height="86" rx="10"/><text class="pipe-t" x="794.2" y="47.4" text-anchor="middle">4. Accelerazione AI</text><text class="pipe-m" x="794.2" y="67.4" text-anchor="middle">(opzionale)</text><path class="pipe-arr" d="M201.5 53.0H237.5" marker-end="url(#pa-processing1)"/><path class="pipe-arr" d="M431.0 53.0H467.0" marker-end="url(#pa-processing1)"/><path class="pipe-arr" d="M660.5 53.0H696.5" marker-end="url(#pa-processing1)"/></svg>

### Passo 1: Impostare il flusso predefinito

In **Preferences > processing > auto-apply pixel workflow defaults** scegli il flusso applicato alle nuove modifiche di file RAW. In darktable {{ dt_version }} il valore predefinito è **scene-referred (sigmoid)**; le alternative scene-referred cambiano solo il modulo di tone mapping abilitato in automatico (filmic rgb, AgX, spektrafilm). Vedi la tabella nella sezione *Parametri principali*.[^pref-processing]

### Passo 2: Configurare le risorse (CPU / Memory)

Vai in **Preferences > processing > CPU / memory**. Qui trovi il menu a tendina **darktable resources**. Le opzioni controllano quattro parametri interni definiti nel file `darktablerc` come `resource_level=a b c d`. Il manuale descrive i tre livelli con queste quote approssimative di memoria di sistema e di memoria GPU:[^pref-processing]

| Livello risorse | Memoria di sistema | Memoria GPU | Indicazione del manuale |
|-----------------|--------------------|-------------|-------------------------|
| **small** | circa 20% | circa 40% | Da usare solo se si eseguono contemporaneamente molte altre applicazioni impegnative. |
| **default** | circa 60% | circa 70% | Consigliato se non si esportano molte immagini, con almeno 16 GB di RAM e 4 GB di memoria GPU. |
| **large** | circa 75% | circa 90% | La scelta migliore se si usa solo darktable e/o si esportano molte immagini. |

!!! note "Due descrizioni nel manuale"
    La pagina di ottimizzazione del manuale esprime gli stessi livelli come frazioni di 1024 (`resource_default=512 8 128 700`, `resource_large=700 16 128 900`, `resource_small=128 4 64 400`): su un sistema con 16 GB di RAM, `default` assegna alla elaborazione dei moduli `16 * 512 / 1024` = 8 GB, e su una GPU da 6 GB circa 3,5 GB, perché il calcolo sottrae 600 MB di headroom. Le percentuali della pagina delle preferenze sono quindi indicative e non coincidono esattamente con questo calcolo.[^mem-perf]

!!! tip "Tuning manuale (Avanzato)"
    Puoi modificare manualmente i parametri nel file di configurazione `darktablerc`. Il manuale sconsiglia di aumentare l'ultimo valore (frazione di memoria GPU): se è troppo alto darktable può ricadere sulla CPU o andare in crash. Il calcolo include un headroom di 600 MB per evitare l'over-allocazione; per sfruttare più memoria GPU consiglia invece il livello **large**.[^mem-perf]

### Passo 3: Attivare OpenCL

In **Preferences > processing > OpenCL**, assicurati che l'opzione **activate OpenCL** sia spuntata. darktable cercherà automaticamente la libreria `libOpenCL.so` (o equivalente Windows) e una GPU con almeno 1GB di memoria.[^activate-opencl]

Se l'opzione è grigia, non è stato trovato hardware o driver OpenCL adatti (vedi sezione Risoluzione problemi). OpenCL può essere attivato e disattivato in qualsiasi momento, con effetto immediato.[^pref-processing] Nella stessa sezione trovi anche **OpenCL fast mode**, che usa un'ottimizzazione più aggressiva del compilatore a costo di una precisione ridotta con una perdita di qualità molto lieve.[^pref-processing]

#### Driver OpenCL

Il pannello **OpenCL drivers** offre un interruttore per la maggior parte dei driver disponibili. Il manuale indica che darktable non deve usare driver inaffidabili e deve avere **un solo driver attivo per dispositivo hardware**: i problemi si verificano di solito quando, oltre al driver del produttore, è installato un altro driver (come `rusticl`) o, su Windows, `OpenCLon12` tramite l'OpenCL Compatibility Pack. Su hardware meno comune, come le schede ARM, occorre attivare l'opzione di ripiego «other platforms». Se sospetti che un driver non funzioni, puoi disattivarlo qui.[^pref-processing]

#### Dispositivi OpenCL

Il pannello **OpenCL devices** elenca tutti i dispositivi rilevati, compresi quelli disabilitati, e sostituisce parte delle modifiche che prima si facevano a mano in `darktablerc`. Compare solo se darktable ha cercato i dispositivi OpenCL all'avvio: manca se OpenCL non è disponibile, se le compilazioni OpenCL sono ancora in corso o se OpenCL era disattivato nelle preferenze all'ultimo avvio.[^pref-processing]

| Controllo | Funzione |
|-----------|----------|
| **use this OpenCL device** | Abilita o disabilita il singolo dispositivo (per esempio una GPU integrata più lenta). Ha effetto dopo il riavvio. Dispositivi identici condividono una sola voce di `darktablerc` e quindi un solo checkbox. |
| **headroom** | Memoria GPU (in MB) che darktable non usa durante l'elaborazione OpenCL (default 600). Ha effetto immediato. Il campo è disattivato se **tuned GPU memory** è spento o se è in uso un solo dispositivo. |
| **tuned GPU memory** | Se attivo, applica gli headroom definiti per dispositivo. Ha effetto immediato; è disattivato se è in uso un solo dispositivo, perché in quel caso darktable lo ignora. |

### Passo 4: Scegliere il profilo di scheduling

Sempre in **Preferences > processing > OpenCL > OpenCL scheduling profile**, seleziona come distribuire il carico tra CPU e GPU:[^scheduling-profile]

| Profilo | Quando usarlo | Comportamento |
|---------|---------------|---------------|
| **default** | Impostazione predefinita. | La GPU elabora il pixelpipe della vista centrale; la CPU elabora quello dell'anteprima. |
| **very fast GPU** | GPU molto veloce. | Entrambi i pixelpipe sono elaborati in sequenza sulla GPU. |
| **multiple GPUs** | Sistema con più GPU. | Entrambi i pixelpipe sono elaborati in parallelo su GPU diverse (vedi la sezione sui dispositivi multipli del manuale). |

## Parametri principali

### Preferenze di Elaborazione (Processing)

| Parametro | Opzioni | Default | Descrizione |
|-----------|---------|---------|-------------|
| **auto-apply pixel workflow defaults** | scene-referred (filmic), scene-referred (sigmoid), scene-referred (AgX), scene-referred (spektrafilm), display-referred (legacy), none | scene-referred (sigmoid) | Sceglie moduli e ordine dei moduli applicati alle nuove modifiche di file RAW.[^pref-processing] |
| **darktable resources** | small, default, large | default | Quota di memoria di sistema e di memoria GPU usata da darktable.[^pref-processing] |
| **activate OpenCL support** | on, off | on | Accelerazione GPU della pipeline classica.[^pref-processing] |
| **OpenCL scheduling profile** | default, very fast GPU, multiple GPUs | default | Distribuzione dei pixelpipe tra CPU e GPU.[^pref-processing] |

Opzioni di **auto-apply pixel workflow defaults**, secondo il manuale:[^pref-processing]

| Opzione | Effetto |
|---------|---------|
| **scene-referred (filmic)** | Presuppone elaborazione in uno spazio RGB lineare. Abilita *filmic rgb*, *exposure* e *color calibration* per le nuove modifiche e imposta l'ordine dei moduli su *v3.0 RAW*. |
| **scene-referred (sigmoid)** (default) | Stesso flusso di *filmic*, ma abilita *sigmoid* come tone mapper al posto di *filmic rgb*. |
| **scene-referred (AgX)** | Stesso flusso di *filmic*, ma abilita *AgX* come tone mapper. |
| **scene-referred (spektrafilm)** | Stesso flusso di *filmic*, ma abilita *spektrafilm* come tone mapper. |
| **display-referred (legacy)** | Modalità storica (predefinita fino a darktable 2.6): presuppone elaborazione soprattutto in Lab, abilita *base curve* e imposta l'ordine dei moduli su *legacy*. Per la cromatic adaptation usa solo *white balance*. |
| **none** | Ordine dei moduli *v3.0 RAW*, *white balance* per la cromatic adaptation; nessun modulo di esposizione o tone mapping abilitato di default. |

Nei flussi scene-referred *color calibration* lavora insieme a *white balance*, che deve essere attivo in modalità «Camera Reference» (viene impostato automaticamente).[^pref-processing] Il manuale precisa che con il flusso *filmic* *exposure* applica un'esposizione automatica di +0,7 EV e abilita «compensate camera exposure».[^pref-processing] La disponibilità di *spektrafilm* in {{ dt_version }} non è verificata sui sorgenti 5.6.2: segui il manuale.

### Preferenze AI (AI Acceleration)

Per utilizzare moduli come *Neural Restore*, devi puntare darktable a una libreria **ONNX Runtime** compatibile con la tua GPU. Questo non è OpenCL, ma un backend separato.[^gpu-accel]

| Parametro | Valori Tipici | Descrizione |
|-----------|---------------|-------------|
| **ONNX Runtime library** | Percorso file (es. `onnxruntime.dll`) | Il percorso della libreria scaricata. Usa il pulsante **detect** per trovarla automaticamente.[^gpu-accel] |
| **AI acceleration** | auto, CUDA, DirectML, CoreML, ROCm, OpenVINO | Seleziona il provider di esecuzione (Execution Provider) basato sulla tua GPU (NVIDIA, AMD, Intel).[^gpu-accel] |

## Risoluzione problemi e Tuning Avanzato

### Tiling e Performance

Se la memoria (RAM o VRAM) insufficiente, darktable usa il **tiling**: l'immagine viene divisa in parti piccole, elaborate e poi ricomposte.[^mem-perf]

*   **Vantaggio**: Permette di elaborare foto grandi anche con poca RAM.
*   **Svantaggio**: è più lento dell'elaborazione senza tiling. Il manuale osserva che con GPU poco potente e molto tiling può convenire eseguire un modulo sulla CPU senza tiling.[^mem-perf]

Se noti elaborazioni lente durante l'esportazione ma fluide nell'interfaccia, è probabile che il tiling si attivi solo a piena risoluzione. Aumenta il livello di risorse a "large" se possibile.

### Debug OpenCL

Se OpenCL non funziona o darktable crasha:

1.  Avvia darktable da terminale con: `darktable -d opencl -d perf`[^activate-opencl][^problems]
2.  Cerca errori come `[opencl_init] FINALLY ...` o messaggi di contesto non creato.
3.  Se il driver è incompatibile o instabile, avvia con `darktable --disable-opencl`. La CPU è altamente ottimizzata e funzionerà comunque correttamente.[^problems][^still-doesnt-work]

!!! warning "Problemi comuni"
    *   **Driver Mismatch**: Assicurati che il modulo kernel del driver corrisponda alla versione di `libOpenCL.so`. Riavvia dopo un aggiornamento driver.[^problems]
    *   **Più driver OpenCL**: Avere installati contemporaneamente driver Intel, AMD e NVIDIA (es. su Windows con OpenCL Compatibility Pack) può causare conflitti. Disabilita quelli non necessari.[^problems]

### Tuning Avanzato (darktablerc)

Per utenti esperti, il manuale 5.6 descrive la configurazione OpenCL per dispositivo in `darktablerc`. La chiave ha il formato `cldevice_versione_nomecanonico=events:on/off asyncmode:on/off device:on/off unifraction: float`; la voce viene creata automaticamente per ogni nuovo dispositivo rilevato al primo avvio:[^mem-perf]

| Parametro | Default | Funzione |
|-----------|---------|----------|
| **events** | on | Usa gli eventi OpenCL quando accoda i kernel.[^mem-perf] |
| **asyncmode** | off | Se `on`, la pipeline gira in modo asincrono per minor latenza; in caso di errori OpenCL o kernel che falliscono riportalo a `off`. Con alcune vecchie schede AMD/ATI può produrre output corrotti.[^mem-perf] |
| **device** | on | `off` disabilita il dispositivo. darktable lo imposta a `off` se rileva un malfunzionamento. Si può cambiare anche da *OpenCL devices* (effetto al riavvio).[^mem-perf] |
| **unifraction** | 0.25 (intervallo 0.02-0.5) | Per i dispositivi che condividono la memoria con la CPU (per esempio Apple silicon o grafica integrata), limita la frazione di memoria usabile da OpenCL.[^mem-perf] |

Il manuale descrive anche, per la scelta tra OpenCL con tiling e CPU senza tiling, un parametro **advantage hint**; la sua collocazione nelle preferenze di {{ dt_version }} non è verificata, quindi non è riportata qui.

## Preferenze di backup (storage)

Nella sezione **Preferences > storage** il manuale 5.6 elenca queste opzioni, che riguardano il database e i file XMP:[^pref-storage]

| Opzione | Valori | Default | Funzione |
|---------|--------|---------|----------|
| **create database snapshot** | never, once a month, once a week, once a day, on close | once a week | Frequenza di creazione degli snapshot del database. |
| **how many snapshots to keep** | numero; `-1` = illimitati | 10 | Snapshot conservati dopo la creazione di uno nuovo, esclusi i backup fatti al cambio di versione di darktable. |
| **create XMP files** | never, on import, after edit | on import | Quando scrivere per la prima volta i file XMP; poi vengono aggiornati a ogni modifica o tag. Il manuale raccomanda «on import» o «after edit». |
| **look for updated XMP files on startup** | on, off | off | Cerca all'avvio XMP modificati da altri software e propone di ricaricarli o sovrascriverli dal database. |

## Risorse aggiuntive

*   [darktable User Manual — GPU acceleration (AI)](https://docs.darktable.org/usermanual/development/en/special-topics/ai/gpu-acceleration/)
*   [darktable User Manual — Activating OpenCL](https://docs.darktable.org/usermanual/development/en/special-topics/opencl/activate-opencl/)
*   [darktable User Manual — Memory & Performance Tuning](https://docs.darktable.org/usermanual/development/en/special-topics/mem-performance/)
*   [darktable User Manual — The Pixelpipe & Module Order](https://docs.darktable.org/usermanual/development/en/darkroom/pixelpipe/the-pixelpipe-and-module-order/)
*   [darktable User Manual — Scheduling Profile](https://docs.darktable.org/usermanual/development/en/special-topics/opencl/scheduling-profile/)

## Fonti

[^mem-perf]: [darktable user manual - memory & performance tuning](https://docs.darktable.org/usermanual/development/en/special-topics/mem-performance/)
[^pref-processing]: Manuale utente di darktable 5.6, sezione «Preferences & Settings > processing» (auto-apply pixel workflow defaults, CPU / memory, OpenCL, OpenCL drivers, OpenCL devices).
[^pref-storage]: Manuale utente di darktable 5.6, sezione «Preferences & Settings > storage» (database, XMP sidecar files).
[^pixelpipe]: [darktable user manual - the pixelpipe & module order](https://docs.darktable.org/usermanual/development/en/darkroom/pixelpipe/the-pixelpipe-and-module-order/)
[^activate-opencl]: [darktable user manual - activating OpenCL in darktable](https://docs.darktable.org/usermanual/development/en/special-topics/opencl/activate-opencl/)
[^gpu-accel]: [darktable user manual - GPU acceleration](https://docs.darktable.org/usermanual/development/en/special-topics/ai/gpu-acceleration/)
[^scheduling-profile]: [darktable user manual - scheduling profile](https://docs.darktable.org/usermanual/development/en/special-topics/opencl/scheduling-profile/)
[^problems]: [darktable user manual - possible problems & solutions](https://docs.darktable.org/usermanual/development/en/special-topics/opencl/problems-solutions/)
[^still-doesnt-work]: [darktable user manual - OpenCL still does not run for me](https://docs.darktable.org/usermanual/development/en/special-topics/opencl/still-doesnt-work/)
