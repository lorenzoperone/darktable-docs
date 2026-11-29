# Bilanciamento colore RGB (color balance rgb)

Il modulo **color balance rgb** è uno strumento avanzato di color grading cinematografico integrato nel flusso scene-referred di darktable. Pensato per interventi correttivi o creativi, si distingue per la sua capacità di manipolare cromaticità, saturazione e luminosità in modo percettivamente uniforme, mantenendo l’intonazione cromatica costante durante le regolazioni [^dt48-color-balance-rgb]. Non è adatto ai principianti: richiede una solida comprensione della teoria del colore e della separazione tra *primary* (correzione neutrale) e *secondary* (stilizzazione creativa) color grading [^dt48-color-balance-rgb].

!!! info "Non è un sostituto di color calibration"
    Il modulo **color balance rgb** opera *dopo* la calibrazione dell’illuminante e non deve essere utilizzato per rimuovere dominanti cromatiche globali. Questo compito spetta al modulo **color calibration**, che agisce in uno spazio fisicamente coerente con i dati RAW [^dt48-color-balance-rgb].

## Panoramica

Il modulo implementa un’estensione migliorata dello standard ASC CDL (American Society of Cinematographers Color Decision List), introducendo maschere luminose parametriche (*shadows*, *mid-tones*, *highlights*) per applicare modifiche selettive su intervalli di luminanza — a differenza del CDL classico, che agisce sull’intera immagine [^dt48-color-balance-rgb].

Opera principalmente in due spazi colore distinti:

- **Spazio lineare RGB personalizzato**: usato per i controlli *4 ways*, *chroma*, *vibrance* e *contrast*. Garantisce una scala lineare della luminanza e una distribuzione uniforme delle tonalità percettive [^dt48-color-balance-rgb].
- **Spazio JzAzBz o darktable UCS**: usato per *saturation* e *brilliance*. Fornisce una gestione percettivamente accurata della cromaticità; delle due formule, solo *darktable UCS (2022)* tiene conto dell’effetto Helmholtz-Kohlrausch (colore vivido che appare più luminoso) [^dt48-color-balance-rgb].

Il modulo produce un output scene-referred, ma può delinearizzare il segnale se abilitati `contrast` o `power`. In uscita, esegue un *soft saturation clipping* a tonalità costante per riportare i colori fuori gamut (es. Rec. 2020) verso valori validi, senza generare artefatti cromatici [^dt48-color-balance-rgb].

## Flusso di lavoro consigliato

Il flusso ideale prevede tre fasi sequenziali, rispettando l’ordine gerarchico della pipeline:

```mermaid
flowchart TD
    A["1. Correzione primaria<br/>(calibrazione colore)"] --> B["2. Color grading<br/>(bilanciamento<br/>colore RGB)"] --> C["3. Compressione tonale<br/>(AGX o Filmic RGB)"]
```

!!! tip "Posizione nella pipeline"
    `color balance rgb` si aspetta dati scene-referred lineari [^dt48-color-balance-rgb]: nell’ordine predefinito della pipeline si trova *dopo* `color calibration` e *prima* del tone mapper (AGX/Filmic RGB/Sigmoid). Puoi regolarlo in qualsiasi momento.

### Passo 1: Scegliere il profilo di partenza

darktable fornisce preset preconfigurati nella sezione *Presets* del modulo:

- **basic colorfulness | standard**: impostazione neutrale, ottimale per iniziare [^dt48-color-balance-rgb][^agx-guide]
- **basic colorfulness | natural skin**, **vibrant colors**, **legacy**: varianti dello stesso gruppo (vedi *Tabella preset built-in*) [^dt48-color-balance-rgb]

### Passo 2: Regolazione globale (scheda Master)

Inizia dalla scheda **Master**, che raccoglie hue shift, vibrance, contrast e i controlli globali (e per maschera tonale) di chroma, saturation e brilliance:

- **Hue shift**: rotazione di tutti i colori sul piano della cromaticità, a luminanza e croma costanti. Utile per correggere spill di luce colorata o cambiare rapidamente il colore di un oggetto; di solito è meglio applicarlo localmente con le maschere.  
  - *Range*: −180° a +180°  
  - *Default*: 0.0° [^dt48-color-balance-rgb]

- **Global vibrance**: aumenta la cromaticità dei colori a bassa croma, preservando quelli già saturi. Ideale per ravvivare tonalità neutre senza esagerare nei rossi o blu.  
  - *Range*: −100% a +100%  
  - *Default*: 0.0% [^dt48-color-balance-rgb]

- **Contrast**: modifica la luminanza a tonalità e croma costanti, con un punto di fulcro regolabile (vedi scheda *Masks*, `contrast gray fulcrum`).  
  - *Range*: −100% a +100%  
  - *Default*: 0.0% [^dt48-color-balance-rgb]

!!! warning "Contrast ≠ Exposure"
    Il controllo `contrast` non è equivalente all’esposizione: agisce sulla pendenza della curva luminosa, non sul livello assoluto. Un valore positivo amplifica la distanza tra zone chiare e scure *intorno al fulcro*, non illumina l’intera immagine [^dt48-color-balance-rgb].

### Passo 3: Affinamento tonale (scheda 4 Ways)

La scheda **4 Ways** contiene quattro gruppi di controlli (*global offset*, *shadows lift*, *highlights gain*, *global power*); ciascuno ha tre cursori: luminance, hue e chroma. Il colore dei mezzi toni è calcolato indirettamente dalle maschere di ombre e luci:

| Sezione | Equivalente CDL | Funzione | Range dei cursori | Default |
|---------|----------------|----------|--------------|---------|
| **Global offset** | Offset | Aggiunge un valore RGB costante a tutti i pixel (come il black offset di exposure); non usa maschere | luminance −100% a +100%, chroma 0% a 100%, hue 0° a 360° | 0 |
| **Shadows lift** | Lift (implementato in modo diverso) | Moltiplica per un valore RGB costante i pixel mascherati dalla maschera ombre | idem | 0 |
| **Highlights gain** | Slope | Moltiplica per un valore RGB costante i pixel mascherati dalla maschera luci | idem | 0 |
| **Global power** | Power | Applica un esponente RGB costante; non è mascherato e richiede normalizzazione tramite `white fulcrum` | idem | 0 |

!!! tip "Offset, lift e gain"
    `global offset` aggiunge un valore costante a tutti i pixel senza maschere, mentre `lift` e `gain` moltiplicano i pixel selezionati rispettivamente dalle maschere ombre e luci [^dt48-color-balance-rgb]. Ogni cursore *hue* ha un selettore che calcola il colore opposto della zona scelta: utile per annullare una dominante.

## Parametri principali

| Parametro | Range | Default | Descrizione |
|-----------|--------|---------|-------------|
| **Hue shift** | −180° to +180° | 0.0° | Rotazione dei colori sul piano della cromaticità a luminanza e croma costanti; di solito meglio applicata localmente con le maschere [^dt48-color-balance-rgb]. |
| **Global vibrance** | −100% to +100% | 0.0% | Aumenta la croma dei colori a bassa croma, evitando di sovraccaricare quelli già saturi [^dt48-color-balance-rgb]. |
| **Contrast** | −100% to +100% | 0.0% | Curva S sulla luminanza, centrata sul `contrast gray fulcrum`. Valori positivi aumentano il contrasto, negativi lo riducono [^dt48-color-balance-rgb]. |
| **Global chroma** | −100% to +100% | 0.0% | Modifica la croma linearmente (non percettivamente). Utile per correzioni tecniche precise [^dt48-color-balance-rgb]. |
| **Global saturation** | −100% to +100% | 0.0% | Modifica la saturazione in spazio JzAzBz o darktable UCS. Preserva l’intonazione cromatica [^dt48-color-balance-rgb]. |
| **Global brilliance** | −100% to +100% | 0.0% | Modifica simultaneamente luminanza e croma in direzione ortogonale alla saturazione: simula un cambio di esposizione percettiva; valori oltre ±20% rischiano di creare artefatti [^dt48-color-balance-rgb]. |

## Parametri avanzati (scheda Masks)

La scheda **Masks** contiene controlli fondamentali per la precisione del grading:

| Parametro | Funzione | Range / default | Fonte |
|-----------|----------|----------------|-------|
| **Shadows fall-off** | Controlla la morbidezza della transizione della maschera ombre | 0%–300%, default 100% | [^dt48-color-balance-rgb] |
| **Mask middle-gray fulcrum** | Luminanza in cui tutte e tre le maschere hanno il 50% di opacità | 0%–100%, default 18.45% | [^dt48-color-balance-rgb] |
| **Highlights fall-off** | Controlla la morbidezza della transizione della maschera luci | 0%–300%, default 100% | [^dt48-color-balance-rgb] |
| **White fulcrum** | Punto di bianco in EV, usato per normalizzare `global power` e i livelli di luminosità | −16 a +16 EV, default 0 EV | [^dt48-color-balance-rgb] |
| **Contrast gray fulcrum** | Punto neutro della curva `contrast`: lasciato inalterato | default 18.45% (di norma intorno a 18–20%) | [^dt48-color-balance-rgb] |
| **Saturation formula** | Algoritmo di saturazione: `JzAzBz (2021)` o `darktable UCS (2022)` | `darktable UCS (2022)` | [^dt48-color-balance-rgb] |

!!! info "Perché darktable UCS è preferibile"
    Il profilo `darktable UCS (2022)` tiene conto dell’effetto Helmholtz-Kohlrausch e offre una mappatura del gamut più precisa ed efficiente rispetto a JzAzBz, con comportamento più uniforme nelle ombre [^dt48-color-balance-rgb].

## Gestione del colore e del gamut

Il modulo include un sistema di protezione automatica del gamut:

- **Soft saturation clipping**: quando i valori di croma superano i limiti del profilo colore di uscita (di default Rec. 2020), vengono scalati in modo dolce a tonalità costante, evitando tagli netti (clipping) [^dt48-color-balance-rgb].
- **Purity**: i parametri `recover purity`, `master purity boost` e `red/green/blue purity boost` non appartengono a `color balance rgb`, ma alle sezioni *primaries* di AgX (purity boost) e sigmoid (recover purity).

## Consigli pratici per migranti da Lightroom/Photoshop

- ✅ **Sostituisci “Vibrance” con `global vibrance`**: dà priorità ai colori a bassa croma senza esagerare nei pixel già molto colorati.
- ✅ **Sostituisci “Split Toning” con `hue shift` + maschere tonali**: usa la pipetta dei cursori *hue* (scheda 4 ways) per trovare l’opposto cromatico di una dominante, poi applica `shadows lift` o `highlights gain` per bilanciare.
- ⚠️ **`global saturation` non equivale a “Saturation” di LR**: agisce in uno spazio percettivo a tonalità costante. Per regolazioni generali puoi preferire `global vibrance`.
- ⚠️ **Attenzione al `global power`**: richiede sempre la regolazione di `white fulcrum` per evitare compressioni asimmetriche. Usa `highlights gain` per interventi più intuitivi [^dt48-color-balance-rgb].

!!! tip "Workflow per immagini in bianco e nero"
    Anche in B/N, `color balance rgb` è potente: usa `shadows lift` per schiarire le ombre senza perdere profondità, `highlights gain` per definire i riflessi, e `hue shift` per controllare la tonalità del grigio. Nota: `global chroma` a −100% non produce un vero monocromatico (resta una leggera dominante) [^dt48-color-balance-rgb].

### Esempio: Bilanciamento cromatico su foto notturna con illuminazione mista  
*Da [ENG] Darktable landscape edit with AI (OERXOFz9lEo) (timestamp 12:30)*  
1. Attiva `color balance rgb` (nella pipeline si trova dopo `color calibration` e prima di AGX).  
2. Nella scheda **Master**, regola `hue shift` per neutralizzare una dominante arancione da lampade stradali.  
3. Nella scheda **4 Ways**, regola `shadows lift` con una `hue` verso il magenta e una `chroma` bassa per attenuare il verde nelle ombre (la `chroma` dei controlli 4 ways non è mai negativa: per correggere una dominante si sposta la tinta verso il colore opposto).  
4. Nella scheda **Masks**, regola `mask middle-gray fulcrum` per allineare il punto di separazione ombre/luci con la scena reale [^OERXOFz9lEo-1230].

### Esempio: Stile “Teal & Orange” su ritratto in esterno  
*Da [ENG] darktable Full edit #1 (DzdGL30lYjU) (timestamp 1513s)*  
1. Parti da zero o da un preset *basic colorfulness* (non esiste un preset nativo teal-orange).  
2. Nella scheda **4 Ways**, imposta `highlights gain` con una `hue` verso il teal e una `chroma` moderata per intensificare il teal nelle luci.  
3. Imposta `shadows lift` con una `hue` verso l’orange e una `chroma` moderata per accentuare l’orange nelle ombre.  
4. Regola `shadows fall-off` e `highlights fall-off` per ottenere transizioni naturali [^DzdGL30lYjU-1513s].

### Esempio: Controllo preciso della tonalità del grigio in B/N  
*Da [ENG] Full b&w edits in darktable (f9szYMJ9wYo) (timestamp 05:45)*  
1. Disattiva `global saturation` e `global vibrance`; usa solo `hue shift` e `global chroma`.  
2. Regola `hue shift` per spostare i toni freddi (blu/viola) verso il neutro.  
3. Nella scheda **4 Ways**, regola `global power` (luminance) per intervenire sui mezzi toni, ad esempio per chiarire i dettagli della pelle.  
4. Riduci leggermente `global chroma` per ridurre la croma residua (a −100% resta comunque una leggera dominante) [^f9szYMJ9wYo-0545].

## Tabella preset built-in

darktable include quattro preset, tutti della famiglia *basic colorfulness*[^dt48-color-balance-rgb]:

| Preset | Quando usarlo |
|---|---|
| **basic colorfulness \| standard** | Punto di partenza neutrale per ogni immagine: il manuale lo indica come impostazione ragionevole per la saturazione dopo il tone mapping |
| **basic colorfulness \| natural skin** | Come *standard*, con una resa più prudente pensata per i toni della pelle |
| **basic colorfulness \| vibrant colors** | Colori più vividi: paesaggi, soggetti colorati |
| **basic colorfulness \| legacy** | Riproduce il comportamento delle prime versioni del modulo (usa la croma globale invece della saturazione) |

Per altri look (teal & orange, bianco e nero, ecc.) non esistono preset nativi: si costruiscono con i controlli del modulo e si salvano come preset propri.

## Domande frequenti

### Problema: `global power` genera clipping asimmetrico nelle luci  
Se `global power` viene applicato senza regolare `white fulcrum`, il segnale viene normalizzato rispetto al valore di default (0 EV), e possono comparire artefatti nei moduli a valle (ad esempio la ricostruzione delle alte luci di filmic rgb). La soluzione è usare la pipetta accanto a `white fulcrum` per selezionare una zona chiara ma non bruciata [^dt48-color-balance-rgb].

### Problema: `hue shift` non sembra avere effetto su immagini in B/N  
Questo avviene perché `hue shift` ruota i colori sul piano della cromaticità a croma costante: senza croma non c’è nulla da ruotare. Per immagini monocromatiche, prima aggiungi un po’ di `global chroma` per introdurre una base di croma manipolabile, quindi `hue shift` [^f9szYMJ9wYo-0545].

### Problema: `global saturation` fa apparire i colori “artificiali”  
Con la formula `JzAzBz (2021)`, che non tiene conto dell’effetto Helmholtz-Kohlrausch, `global saturation` può dare colori “artificiali”. Passa a `darktable UCS (2022)` nella scheda **Masks** (è già il default dei nuovi preset *basic colorfulness*, tranne *legacy*), che tiene conto di quell’effetto e ha una mappatura del gamut più accurata ed efficiente [^dt48-color-balance-rgb].

## Riferimenti visuali

![Interfaccia del modulo color balance rgb (Bilanciamento colore RGB) in darktable](../images/ui-color-balance-rgb.png)
*Il modulo «color balance rgb» (Bilanciamento colore RGB) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- 📘 **Manuale ufficiale darktable – color balance rgb**:  
  [https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-balance-rgb/](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-balance-rgb/) [^dt48-color-balance-rgb]
- ▶️ **Video tutorial “Colour balance rgb” (A Dabble in Photography)**:  
  Analisi approfondita di chroma vs saturazione, gestione del gamut e workflow Teal & Orange.  
  [https://www.youtube.com/watch?v=SmeUXCtNNh0](https://www.youtube.com/watch?v=SmeUXCtNNh0) [^color-balance-rgb-video]
- ▶️ **Video tutorial “Full b&w edits in darktable”**:  
  Esempio pratico di utilizzo di `color balance rgb` in contesto monocromatico con maschere tonali.  
  [https://www.youtube.com/watch?v=f9szYMJ9wYo](https://www.youtube.com/watch?v=f9szYMJ9wYo) [^bw-edit-video]
- ▶️ **Video tutorial “New Release: darktable 5.2”**:  
  Dimostrazione degli aggiornamenti a `color balance rgb` inclusi in darktable 5.2, con focus su prestazioni e nuovi preset.  
  [https://www.youtube.com/watch?v=YcLJMaDbfRA](https://www.youtube.com/watch?v=YcLJMaDbfRA) [^dt52-release-video]

## Fonti

[^dt48-color-balance-rgb]: darktable user manual - color balance rgb, official documentation, 2026-04-10
[^agx-guide]: [ENG] A guide to AgX in darktable, video-tutorials, A Dabble in Photography, 2026-04-12
[^color-balance-rgb-video]: [ENG] Colour balance rgb, video-tutorials, A Dabble in Photography, 2026-04-12
[^bw-edit-video]: [ENG] Full b&w edits in darktable for street photography, video-tutorials, A Dabble in Photography, 2026-04-12
[^dt52-release-video]: [ENG] New Release: darktable 5.2, video-tutorials, A Dabble in Photography, 2026-04-12
[^DzdGL30lYjU-1513s]: [ENG] darktable Full edit #1, timestamp 1513s, A Dabble in Photography, 2026-04-12
[^f9szYMJ9wYo-0545]: [ENG] Full b&w edits in darktable for street photography, timestamp 05:45, A Dabble in Photography, 2026-04-12
[^OERXOFz9lEo-1230]: [ENG] Darktable landscape edit with AI, timestamp 12:30, A Dabble in Photography, 2026-04-12
