# Profilo colore di ingresso (input color profile)

Il modulo **input color profile** definisce come darktable interpreterà i dati cromatici dell’immagine in ingresso, convertendoli dallo spazio colore nativo della sorgente (fotocamera, scanner, file JPEG/TIFF) a uno spazio colore di lavoro standardizzato. È un modulo *obbligatorio*: i moduli successivi della pipeline non devono occuparsi delle specificità del dispositivo di ingresso, perché lavorano in uno spazio colore comune[^manual-48-input].

!!! info "Comportamento predefinito"
    Per i file RAW il modulo applica di norma una matrice colore standard o *enhanced* specifica per il modello di fotocamera. Se l'immagine contiene informazioni sullo spazio colore incorporate (ad esempio un profilo ICC), il modulo le usa. L'utente può anche specificare esplicitamente uno spazio colore o fornire un profilo ICC personalizzato[^manual-48-input].

## Panoramica

Il modulo svolge tre funzioni fondamentali:

1. **Mappatura del colore da sensore** — applica una matrice colore standard o *enhanced* specifica per il modello di fotocamera[^manual-48-input].
2. **Gestione profili ICC embedded** — riconosce e applica automaticamente i profili ICC inclusi in file a bassa gamma dinamica come JPEG o in file RAW DNG[^manual-48-input]. Se presente, il tooltip sul menù a tendina mostra i dettagli del profilo incorporato.
3. **Controllo del gamut** — limita i colori fuori gamma tramite *gamut clipping*, prevenendo artefatti come pixel neri in aree di blu saturi (es. cieli al tramonto con luci LED)[^manual-48-input].

A differenza di Lightroom, darktable non “assume” uno spazio colore di ingresso: ogni RAW viene trattato con una matrice calibrata per quel sensore, garantendo coerenza tra modelli diversi[^dt54-update]. Anche per le immagini non-RAW (es. JPEG) il modulo resta obbligatorio e usa per default il profilo incorporato, se presente[^manual-48-input].

## Flusso di lavoro consigliato

Per i RAW il modulo lavora in automatico: di norma non serve intervenire.

!!! tip "Per i RAW, di norma, lascia il default"
    Per file RAW lascia `input profile` sulla matrice proposta da darktable (standard o *enhanced*, se disponibile per la tua fotocamera). L'*enhanced matrix* è pensata per un look più vicino a quello del produttore della fotocamera[^manual-48-input].

### Passo 1: Verifica del profilo automatico

All’apertura di un RAW:
- Controlla che il menù `input profile` mostri la matrice (standard o *enhanced*) per la tua fotocamera.
- Se vedi `embedded icc profile`, l’immagine contiene un profilo ICC incorporato (tipico di JPEG o DNG), che darktable usa per default; puoi ripristinarlo selezionando questa voce[^manual-48-input].
- Passa il mouse sul menù: il tooltip mostra i dettagli del profilo incorporato[^manual-48-input].

### Passo 2: Profilo personalizzato (solo per casi avanzati)

Puoi fornire un profilo ICC personalizzato:
- Ottenuto con uno strumento esterno (es. `Argyll CMS`) o dal software fornito con la fotocamera
- Salvato in `color/in` nella cartella di configurazione di darktable (o in `share/darktable/color/in` nella cartella di installazione); queste cartelle non vengono create dall’installazione, vanno create a mano[^manual-48-input]
- Potrebbe essere necessario attivare il modulo `unbreak input profile` per usarlo[^manual-48-input]

!!! warning "Profilazione custom = rischio alto"
    I profili personalizzati richiedono calibrazione precisa del sensore. Un ICC non adatto al sensore falsa la mappatura dei colori: usa profili realizzati per la tua fotocamera[^manual-48-input].

## Parametri principali

| Parametro | Range / Opzioni | Default | Descrizione |
|-----------|-----------------|---------|-------------|
| **input profile** | Matrici colore (standard ed *enhanced*), `embedded icc profile`, profili ICC in `color/in` | Matrice standard o *enhanced* per i RAW<br>`embedded icc profile` per JPEG/DNG con profilo incorporato | Seleziona la matrice o il profilo da applicare. Le matrici *enhanced* sono disponibili solo per alcuni modelli di fotocamera[^manual-48-input]. |
| **working profile** | Elenco di profili RGB | `linear Rec. 2020 RGB` | Spazio colore usato dai moduli di elaborazione (ogni modulo può richiederne uno alternativo, con conversione). `linear Rec. 2020 RGB` è una buona scelta nella maggior parte dei casi[^manual-48-input]. |
| **gamut clipping** | `off` oppure un profilo RGB (`linear Rec. 2020 RGB`, `Adobe RGB (compatible)`, `sRGB`, `linear Rec. 709 RGB`) | `off` | Attiva il meccanismo di taglio dei colori fuori gamma, limitandoli al gamut del profilo scelto. Nella maggior parte dei casi va lasciato `off`; può servire in presenza di artefatti (pixel neri in zone di blu intenso o luci LED)[^manual-48-input]. |

## Gamut Clipping: quando e come usarlo

Il clipping è un intervento di emergenza, non una regolazione standard:

- **Attivalo solo se**:  
  - L’immagine mostra **pixel neri isolati** in aree di blu saturo (es. cielo notturno con luci LED, neon blu)  
  - L’immagine contiene sorgenti luminose blu molto sature[^manual-48-input]

- **Scegli il profilo di gamut clipping**: scegli quello che evita gli artefatti mantenendo la massima dinamica cromatica:  
  | Profilo | Clipping |  
  |---------|----------|  
  | `linear Rec. 2020 RGB` | Più ampia gamma di colori non tagliati[^manual-48-input] |  
  | `Adobe RGB (compatible)` | Più ampia gamma di colori non tagliati[^manual-48-input] |  
  | `sRGB` | Clipping più stretto[^manual-48-input] |  
  | `linear Rec. 709 RGB` | Clipping più stretto[^manual-48-input] |  

!!! tip "Test rapido"
    Se nell’immagine non compaiono pixel neri artefatti in corrispondenza di blu saturi, il clipping non è necessario[^manual-48-input].

## Interazione con altri moduli

`input color profile` influenza direttamente:

- **Moduli successivi**: lavorano nel `working profile`; ogni modulo può specificare uno spazio alternativo, e in quel caso darktable esegue una conversione[^manual-48-input].
- **`output color profile`**: il profilo usato in esportazione è controllato da quel modulo, non da `input color profile`[^manual-48-input].

## Consigli pratici per migranti da Lightroom

| Problema Lightroom | Soluzione darktable | Riferimento |
|---------------------|----------------------|-------------|
| “I colori non corrispondono all’anteprima della fotocamera” | Usa la matrice *enhanced* (disponibile solo per alcuni modelli), pensata per un look più vicino a quello del produttore[^manual-48-input] | [^manual-48-input] |
| “Le immagini JPEG sembrano sbiadite” | Il profilo incorporato è usato per default; per ripristinarlo seleziona `embedded icc profile`[^manual-48-input] | [^manual-48-input] |
| “Voglio replicare il look della fotocamera” | Usa la matrice *enhanced*, progettata per un look più vicino a quello del produttore[^manual-48-input] | [^manual-48-input] |

### Esempio: Calibrazione del bianco per fotocamera specifica  
*Da [ENG] darktable Full edit #1 (timestamp 02:00–06:20)*[^agx-guide]  
1. Scatta un’immagine RAW a un foglio bianco illuminato in luce diffusa (D50)  
2. Importa l’immagine in darktable e apri il modulo `white balance`  
3. Usa il color picker per selezionare un’area neutra: verranno mostrati i coefficienti corrispondenti[^agx-guide]  
4. Clicca su `+` per creare un nuovo preset, rinominalo con il modello (es. `GFX100s`) e abilita `only show this preset for matching images`[^agx-guide]  
5. Applica il preset a tutte le immagini dello stesso modello: verrà caricato automaticamente in `white balance`, garantendo coerenza[^agx-guide]

### Esempio: Gestione di immagini JPEG con profilo incorporato  
*Da [ENG] Lowlight photos in darktable (timestamp 00:30–01:40)*[^lowlight-video]  
1. Apri un file JPEG con profilo ICC incorporato (es. `sRGB IEC61966-2.1`)  
2. Verifica che `input profile` mostri `embedded icc profile`: il tooltip mostrerà i dettagli del profilo incorporato[^lowlight-video]  
3. Imposta `working profile` su `linear Rec. 2020 RGB` — **non** su `sRGB` — per preservare la dinamica cromatica durante l’editing[^lowlight-video]  
4. Regola `exposure` e `AGX` in modo lineare: l’output rimarrà coerente anche se il JPEG originale era compresso[^lowlight-video]

### Esempio: Ripristino di un RAW con matrice errata  
*Da [ENG] Full b&w edits in darktable for street photography (timestamp 02:05–04:50)*[^bw-video]  
1. Se un’immagine RAW mostra dominanti cromatiche irrecuperabili (es. verde oliva su pelle), controlla `input profile`: se non è già la matrice *enhanced* (disponibile solo per alcuni modelli), prova a selezionarla[^bw-video]  
2. Dopo il cambio, controlla `white balance` e `color calibration`[^bw-video]  
3. La correzione non richiede il reset dei moduli successivi[^bw-video]

## Domande frequenti

### Problema: “Il modulo input color profile è disabilitato e non posso cambiarlo”  
Il modulo è obbligatorio e non va disattivato. Il profilo però si può cambiare dal menù `input profile`: per i RAW darktable propone di default una matrice specifica per la fotocamera[^manual-48-input].

### Problema: “Ho importato un profilo ICC personalizzato ma non appare nel menù”  
Verifica che il file `.icc` sia stato copiato in `color/in` nella cartella di configurazione di darktable (oppure in `share/darktable/color/in` nella cartella di installazione): queste cartelle non vengono create dall’installazione, vanno create a mano. Potrebbe inoltre essere necessario attivare il modulo `unbreak input profile`[^manual-48-input].

### Problema: “L’immagine RAW sembra ‘piatta’ dopo l’apertura”  
È atteso: `input color profile` converte i dati in uno spazio lineare (`linear Rec. 2020 RGB`) senza correzione tonale. Il contrasto e la saturazione verranno aggiunti successivamente da `filmic rgb`, `AGX` o `tone curve`[^pixls-rgb-lab].

## Tabella preset built-in

| Preset | Quando usarlo | Note |
|---|---|---|
| Matrice standard | Tutti i RAW — valore predefinito | Matrice colore specifica per il modello di fotocamera[^manual-48-input] |
| Matrice *enhanced* | RAW di alcuni modelli di fotocamera | Pensata per un look più vicino a quello del produttore[^manual-48-input] |
| `linear Rec. 2020 RGB` | Workflow scene-referred avanzato (es. HDR, color grading) | Spazio di lavoro predefinito di darktable, adatto alla maggior parte dei casi[^manual-48-input] |
| `embedded icc profile` | JPEG/DNG con profilo incorporato | Il tooltip mostra i dettagli del profilo incorporato[^manual-48-input] |

## Riferimenti visuali

![Interfaccia del modulo input color profile (Profilo colore di ingresso) in darktable](../images/ui-color-profiles.png)
*Il modulo «input color profile» (Profilo colore di ingresso) nell'interfaccia di darktable (vista darkroom).*

## Risorse aggiuntive

- **Manuale ufficiale darktable — Input Color Profile**[^manual-48-input]  
- **Video tutorial: “The darktable pipeline for beginners”** — spiegazione visiva della posizione del modulo nella pipeline[^pipeline-beginner]  
- **Video tutorial: “darktable 3.8 What is new?”** — introduzione al supporto CR3 e alle enhanced matrices[^dt38-new]  
- **Video tutorial: “Some Color calibration ideas”** — dimostrazione pratica dell’effetto di una matrice errata sul verde dello sfondo[^color-calibration-ideas]  

## Fonti

[^manual-48-input]: darktable user manual — input color profile, https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/input-color-profile/
[^pipeline-beginner]: [ENG] The darktable pipeline for beginners, https://www.youtube.com/watch?v=1nPW6WPhhTo
[^dt38-new]: [ENG] darktable 3.8 What is new?, https://www.youtube.com/watch?v=5smugZ5pXN0
[^dt54-update]: [ENG] New Release: darktable 5.2, https://www.youtube.com/watch?v=YcLJMaDbfRA
[^color-calibration-ideas]: [ENG] Some Color calibration ideas, https://www.youtube.com/watch?v=MJJR8DJ3rr8
[^agx-guide]: [ENG] darktable Full edit #1, https://www.youtube.com/watch?v=DzdGL30lYjU
[^pixls-rgb-lab]: PIXLS.US — Darktable 3:RGB or Lab? Which Modules? Help!, https://pixls.us/articles/darktable-3-rgb-or-lab-which-modules-help/
[^lowlight-video]: [ENG] Lowlight photos in darktable, https://www.youtube.com/watch?v=O7wXgmQZqiU
[^bw-video]: [ENG] Full b&w edits in darktable for street photography, https://www.youtube.com/watch?v=f9szYMJ9wYo
