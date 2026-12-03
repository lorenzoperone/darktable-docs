# Grana (grain)

Il modulo **grain** simula la grana tipica delle pellicole analogiche, aggiungendo una texture sottile e organica all’immagine. A differenza di filtri di rumore o di sfocatura, il grain opera in modo fisicamente plausibile: è calcolato esclusivamente sul canale **L** dello spazio colore **Lab**, preservando la struttura cromatica e la nitidezza dei dettagli[^dt48-grain]. Questo approccio lo rende particolarmente adatto per applicazioni artistiche (ritratti, street, b/n) dove si desidera un aspetto “cinematografico” senza compromettere la definizione o introdurre artefatti cromatici[^darktable-fr-grain-2016].

!!! info "Grain lavora solo sul canale L di Lab"
    Il modulo non modifica i canali a/b di Lab, né i canali RGB. Questo significa che il grain è *luminoso*, non cromatico: non altera la saturazione, la tonalità o la bilancia dei colori. Secondo la scheda tecnica il modulo lavora con ingresso non-lineare, Lab, display-referred[^dt48-grain].

## Panoramica

Il modulo grain è intenzionalmente minimalista: offre tre controlli, scalati per emulare comportamenti realistici della pellicola:

1. **Coarseness** (dimensione della grana): controlla la scala spaziale del pattern, mappata approssimativamente su una scala ISO equivalente. Il cursore è espresso in ISO equivalenti (da 20 a 6400 ISO, default 1600 ISO): valori più alti simulano pellicole ad alta sensibilità, con grana più grossa[^dt48-grain].
2. **Strength** (intensità della grana): regola l’ampiezza della variazione di luminanza introdotta dal pattern. Non è un semplice “opacità”: agisce come un guadagno sul segnale di grana, influenzando sia il contrasto locale che la percezione della profondità tonale[^dt48-grain].
3. **Mid-tones bias** (0%–100%, default 100%): all'aumentare del bias la grana diventa meno visibile nelle ombre e nelle alte luci[^dt48-grain].

A differenza di altri software (es. Lightroom), darktable **non genera grana parametrica in tempo reale tramite shader GPU**, ma utilizza un algoritmo deterministico basato su noise Perlin semplificato, calcolato in CPU durante la pipeline di elaborazione. Ciò garantisce riproducibilità perfetta tra sessioni e dispositivi, ma richiede un leggero overhead computazionale[^dt44-performance].

## Flusso di lavoro consigliato

Il grain è un modulo *finale*, da applicare **dopo** tutti gli interventi di correzione tonale, cromatica e geometrica. La sua posizione ideale nella pipeline è subito prima del modulo **output color profile**, per garantire che la grana sia integrata correttamente nello spazio di destinazione[^darktable-fr-grain-2016].

<svg class="pipe" viewBox="0 0 900 226" role="img" aria-label="1. Esposizione + WB + rumore → 2. Tone mapping (AGX/Filmic) → 3. Correzioni cromatiche → 4. Grana (posizione ottimale) → 5. Profilo output + esporta"><defs><marker id="pa-grain1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="144.0" y="47.4" text-anchor="middle">1. Esposizione +</text><text class="pipe-m" x="144.0" y="67.4" text-anchor="middle">WB + rumore</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">2. Tone mapping</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">(AGX/Filmic)</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Correzioni</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">cromatiche</text><rect class="pipe-box" x="163.0" y="130" width="268.0" height="86" rx="10"/><text class="pipe-t" x="297.0" y="167.4" text-anchor="middle">4. Grana</text><text class="pipe-m" x="297.0" y="187.4" text-anchor="middle">(posizione ottimale)</text><rect class="pipe-box" x="469.0" y="130" width="268.0" height="86" rx="10"/><text class="pipe-t" x="603.0" y="167.4" text-anchor="middle">5. Profilo output</text><text class="pipe-m" x="603.0" y="187.4" text-anchor="middle">+ esporta</text><path class="pipe-arr" d="M278.0 53.0H314.0" marker-end="url(#pa-grain1)"/><path class="pipe-arr" d="M584.0 53.0H620.0" marker-end="url(#pa-grain1)"/><path class="pipe-arr" d="M756.0 96.0V113.0H297.0V128.0" marker-end="url(#pa-grain1)"/><path class="pipe-arr" d="M431.0 173.0H467.0" marker-end="url(#pa-grain1)"/></svg>

!!! tip "Grain non è rumore: usalo per il carattere, non per mascherare"
    Il grain non sostituisce la riduzione del rumore. Se l’immagine presenta rumore digitale (granulosità casuale, artefatti cromatici), applicare prima `denoise (profiled)` o `denoise (wavelets)`. Il grain va aggiunto *solo* quando il segnale è pulito: serve a dare personalità, non a nascondere difetti[^darktable-fr-grain-2016].

### Passo 1: Coarseness — scegli la “pellicola”

Il primo passo è impostare la dimensione della grana in base all’effetto desiderato:

- **Basso**: grana fine. Ideale per ritratti in studio o paesaggi ad alta definizione[^dt48-grain].
- **Medio**: grana media, usata comunemente per street photography e reportage[^darktable-fr-grain-2016].
- **Alto**: grana marcata; richiede immagini ben esposte e con buon contrasto, altrimenti rischia di apparire artificiale[^dt48-grain].

!!! warning "Evita valori eccessivi"
    Valori molto alti di coarseness producono pattern grandi e regolari, perdendo l’aspetto organico della pellicola[^dt48-grain].

### Passo 2: Strength — regola la “presenza”

La forza controlla quanto la grana influenzi la percezione visiva:

- **Basso**: grana quasi impercettibile, utile per dare “calore” a immagini digitali troppo lisce (il default è 25%).
- **Medio**: intensità sufficiente per creare profondità e coesione visiva senza dominare la scena[^darktable-fr-grain-2016].
- **Alto**: effetto marcato, adatto a stili vintage o b/n ad alto impatto[^dt48-grain].

## Parametri principali

| Parametro | Range | Default | Descrizione |
|-----------|--------|---------|-------------|
| **Coarseness** | 20 – 6400 ISO | 1600 ISO | Scala della grana, espressa in ISO equivalenti[^dt48-grain]. |
| **Strength** | 0% – 100% | 25% | Intensità del pattern di grana. Non è un’opacità: modula l’escursione di luminanza del noise[^dt48-grain]. |
| **Mid-tones bias** | 0% – 100% | 100% | Più alto = grana meno visibile in ombre e alte luci[^dt48-grain]. |

## Consigli avanzati

### Combinazione con il modulo `blurs`

Il grain può essere potenziato da una leggera sfocatura selettiva dello sfondo, per simulare l’effetto “bokeh granuloso” delle pellicole cinematografiche. Procedi così:

1. Applica `blurs` con tipo `lens`, con raggio contenuto  
2. Usa una maschera disegnata per isolare solo lo sfondo  
3. Applica `grain` globalmente con `coarseness` e `strength` moderati  
4. Verifica che la grana sul soggetto rimanga più definita rispetto allo sfondo  

### Grano per immagini in bianco e nero

Nel workflow b/n, il grain è fondamentale per sostituire la “struttura” persa con la rimozione del colore. Come orientamento:

- `Coarseness`: medio-alta (per enfatizzare la trama della pelle o del tessuto)  
- `Strength`: più alta rispetto al colore, perché la grana diventa l’unica fonte di texture  
- Per il b/n con [monochrome](monochrome.md) (che come grain lavora in Lab, display-referred) controlla a occhio il risultato della grana: l'ordine dei due moduli influisce sull'aspetto[^pixls-bw-conversion].

### Performance e compatibilità

- Il modulo `grain` è stato ottimizzato per prestazioni in darktable 4.4+: il codice SSE2 è stato rimosso e sostituito con implementazioni parallele più efficienti[^dt44-performance].  
- Funziona in tutti i flussi di lavoro (scene-referred e display-referred), ma dà risultati più coerenti nel primo[^dt44-performance].  
- Supporta il blending, quindi si possono usare maschere (disegnate o parametriche) per applicarlo selettivamente.

### Esempio: Simulazione Kodak Tri-X 400 da Weekly Edit 20  
*Da [Weekly Edit 20: Rajoutons du grain — darktable FR](https://darktable.fr/posts/2016/12/traitement-par-darktable-20-rajoutons-du-grain/) (timestamp 870s)*  
1. Carica l’immagine RAW (es. `Welder RAW`) e applica `exposure` per correggere l’esposizione a +0.7 EV  
2. Imposta `white balance` su `Flash` (corrispondente alla illuminazione di scatto)  
3. Nel modulo `grain`, regola `coarseness` e `strength = 48%` per adattare la grana al tono del volto  
4. Confronta con lo screenshot a 870s: il grano appare uniforme sulle zone chiare, con minima accentuazione sui bordi oculari[^darktable-fr-grain-2016]  
### Esempio: Maschera manuale per grana selettiva  
*Da [Weekly Edit 20 — darktable FR](https://darktable.fr/posts/2016/12/traitement-par-darktable-20-rajoutons-du-grain/) (timestamp 1198s)*  
1. Attiva la maschera disegnata (`drawn mask`) e traccia un path preciso intorno al soggetto (es. insetto su foglia)  
2. Nel modulo `grain`, clicca sull’icona della maschera (icona a forma di cerchio con punto centrale) per abilitare l’applicazione selettiva  
3. Imposta `strength = 32%` e una `coarseness` bassa per ottenere una grana fine ma presente sul soggetto  
4. Disattiva la maschera per verificare che lo sfondo rimanga privo di grana: la transizione deve essere netta senza frange[^darktable-fr-grain-2016]  
## Tabella preset built-in

Il modulo `grain` non include preset integrati: le simulazioni di pellicola si ottengono regolando a mano `coarseness`, `strength` e `midtones bias`.

## Domande frequenti

### Problema: Grain non appare dopo l’export in JPEG  
Il grain è calcolato sul canale L di Lab, ma alcuni profili ICC di output (es. `sRGB` con gamma 2.2) comprimono eccessivamente le variazioni di luminanza sottili. Inoltre, l’export JPEG con qualità <95% introduce artefatti che mascherano la grana. Soluzione: usare `output color profile` con `sRGB (linear)` o `Adobe RGB (1998)` e impostare `JPEG quality = 98%`[^dt48-grain].

### Problema: Effetto “plastico” o “digitale” anche con bassi valori di strength  
Questo accade quando `grain` è applicato *prima* di `filmic rgb` o `base curve`. Il modulo `grain` richiede un segnale già mappato in uno spazio tonale stabile: se applicato su dati lineari non compressi, la sua variazione di luminanza viene amplificata artificialmente. Soluzione: posizionare `grain` *dopo* `filmic rgb` e *prima* di `output color profile`[^dt44-performance].

### Problema: Grana visibile solo su monitor 4K, invisibile su schermo standard  
Dipende dalla densità di pixel e dalla distanza di visione. Il pattern di grana è fisso in pixel, non scalato. Su monitor ad alta densità (≥220 PPI), la grana è percepibile a 50 cm; su schermi standard (≤110 PPI), serve avvicinarsi a ≤30 cm. Soluzione: aumentare leggermente `coarseness` per schermi Retina/4K, mantenendo `strength` invariato[^dt48-grain].

### Problema: Grana scompare dopo aver applicato `censorize` su parte dell’immagine  
Il modulo `censorize` applica un blur gaussiano seguito da rumore luminoso, che sovrascrive il pattern di `grain`. Soluzione: applicare `censorize` *prima* di `grain`, oppure usare `blurs` + `grain` per simulare un effetto di bokeh granuloso senza perdere il controllo globale[^blurs-ref].

## Riferimenti visuali

![Interfaccia del modulo grain (Grana) in darktable](../images/ui-grain.png)
*Il modulo «grain» (Grana) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- [darktable user manual — grain module](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/grain/)  
- [Weekly Edit 20: Rajoutons du grain — darktable FR (video tutorial)](https://darktable.fr/posts/2016/12/traitement-par-darktable-20-rajoutons-du-grain/)  
- [Performance improvements in darktable 4.4 — official notes](https://darktable.fr/posts/2023/06/notes-version-4.4/#am%C3%A9lioration-des-performances)  
- [PIXLS.US — Digital B&W Conversion (GIMP)](https://pixls.us/articles/digital-b-w-conversion-gimp/) (principi applicabili anche a grain in b/n)  
- [darktable user manual — blurs module](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/blurs/)  
- [darktable user manual — denoise (profiled) module](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/denoise-profiled/)  

## Fonti

[^dt48-grain]: darktable user manual - grain, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/grain/
[^darktable-fr-grain-2016]: Weekly Edit 20: Rajoutons du grain - darktable FR, https://darktable.fr/posts/2016/12/traitement-par-darktable-20-rajoutons-du-grain/
[^dt44-performance]: Version 4.4.0 - darktable FR, https://darktable.fr/posts/2023/06/notes-version-4.4/#am%C3%A9lioration-des-performances
[^pixls-bw-conversion]: PIXLS.US - Digital B&W Conversion (GIMP), https://pixls.us/articles/digital-b-w-conversion-gimp/
[^blurs-ref]: darktable user manual - blurs, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/blurs/
