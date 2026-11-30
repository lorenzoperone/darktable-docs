# Contrasto e texture (contrast & texture)

Il modulo **contrast & texture** aumenta il contrasto locale esaltando i dettagli e preservando i bordi.[^manuale-contrast-texture] È il corrispettivo scene-referred del modulo display-referred **local contrast**. Si può usare sia per dare «punch» (nuvole, fogliame) sia per ammorbidire zone affollate (pelle, sfondi disordinati). Gestisce inoltre luci e ombre, come equivalente scene-referred di **shadows and highlights**.[^manuale-contrast-texture]

!!! note "Disponibilità"
    Il modulo non è presente nel sorgente del tag `release-5.6.2`: lo si trova solo nel ramo di sviluppo (`master`). Descrizione e controlli vengono dal manuale 5.6 e dal ramo di sviluppo (commit `bca8212`) e potrebbero cambiare.[^src-contrastntexture]

## Scheda tecnica

| Voce | Valore |
|---|---|
| Descrizione | migliorare il contrasto locale ed intervenire su luci e ombre (manuale: esaltare i dettagli preservando i bordi) |
| Scopo | creativo |
| Ingresso | lineare, RGB, scene-referred |
| Elaborazione | lineare, RGB |
| Uscita | lineare, RGB, scene-referred |

Dati dal manuale[^manuale-contrast-texture] e da `description()` nel sorgente.[^src-contrastntexture] Il modulo è nel gruppo *effetti* e supporta il blending.[^src-contrastntexture]

## Come funziona

Il modulo usa lo stesso filtro guidato indipendente dall'esposizione (eigf) che **tone equalizer** impiega per la sua maschera guidata. Essendo indipendente dall'esposizione, la forza dell'effetto resta coerente tra ombre e luci. La scala dei dettagli interessati si regola con i controlli, e tre livelli distinti si possono trattare separatamente.[^manuale-contrast-texture]

Il controllo **noise bias** limita l'amplificazione del rumore nelle ombre, che altrimenti verrebbe esaltato insieme ai dettagli reali perché per l'algoritmo è anch'esso contrasto locale.[^manuale-contrast-texture]

Per effetti più articolati si possono usare più istanze del modulo, ciascuna su una scala diversa e, volendo, mascherata su parti diverse dell'immagine.[^manuale-contrast-texture]

## Quando usarlo nel flusso scene-referred

- Come primo strumento di contrasto locale scene-referred, al posto di **local contrast** (display-referred).[^manuale-contrast-texture]
- Per recuperare o rinforzare ombre e luci a una data scala di dettaglio, in alternativa a **shadows and highlights**.[^manuale-contrast-texture]
- Il manuale lo presenta come primo passo verso uno strumento scene-referred più completo; per interventi per scala di frequenza con splines resta disponibile il [contrast equalizer](contrast-equalizer.md), che lavora nel dominio wavelet.[^manuale-contrast-texture]

Alternative: [contrasto locale](local-contrast.md) (display-referred), [contrast equalizer](contrast-equalizer.md), [diffuse or sharpen](diffuse-sharpen.md).

## Controlli

Più controlli hanno un pulsante di visualizzazione della maschera; ne può essere attivo uno solo alla volta.[^manuale-contrast-texture]

| Sezione | Controllo | Effetto |
|---|---|---|
| (in cima) | *show gain graph* | Grafico del guadagno totale per dimensione di dettaglio.[^src-contrastntexture] |
| (in cima) | **base detail level** | Determina la scala usata da luci, ombre e dettagli grossolani/medi/fini. Valori più alti agiscono su dettagli più fini, più bassi su dettagli più grossolani. Il pulsante maschera mostra il risultato del filtro passa-basso usato per ombre (blu) e luci (giallo).[^manuale-contrast-texture] |
| texture | **coarse details** | Contrasto locale a bassa frequenza.[^manuale-contrast-texture] |
| texture | **medium details** | Contrasto locale a frequenza intermedia.[^manuale-contrast-texture] |
| texture | **fine details** | Alta frequenza; può servire per la nitidezza.[^manuale-contrast-texture] |
| contrast | **highlights** | Luci alla scala del base detail level.[^manuale-contrast-texture] |
| contrast | **shadows** | Ombre alla scala del base detail level.[^manuale-contrast-texture] |
| filter settings | **halo control** | Valori più alti sopprimono gli aloni a scapito dei dettagli attorno ai bordi; più bassi consentono più aloni e più contrasto locale.[^manuale-contrast-texture] |
| filter settings | **noise bias** | Aggiunge una polarizzazione alla stima della luminanza per ridurre l'amplificazione del rumore nelle ombre; valori alti sopprimono più rumore ma riducono anche il dettaglio reale in quelle zone.[^manuale-contrast-texture] |

Con highlights e shadows, un base detail level più basso tende a rinforzare il contrasto locale in quelle regioni, uno più alto a renderlo più piatto.[^manuale-contrast-texture]

## Parametri

Intervalli e default dei cursori **non sono verificati**: il modulo non è nel sorgente di darktable 5.6.2 (vedi la nota *Disponibilità*), quindi la pagina descrive solo i controlli. Per gli ultimi valori usa la versione di darktable che hai installato.

## Note d'uso

- Il manuale indica il modulo anche per ammorbidire zone affollate (pelle, sfondi disordinati).[^manuale-contrast-texture]
- Regola base detail level insieme ai pulsanti maschera dei tre livelli per vedere quali scale stai modificando.[^manuale-contrast-texture]
- Se noti aloni, alza halo control; se l'effetto è troppo smorzato, abbassalo.[^manuale-contrast-texture]
- Se il rumore nelle ombre aumenta, alza noise bias.[^manuale-contrast-texture]
- Il feedback sul modulo è richiesto dagli sviluppatori sul forum pixls.us.[^manuale-contrast-texture]

## Fonti

[^manuale-contrast-texture]: Manuale utente darktable 5.6, sezione *processing modules*, modulo contrast & texture.
[^src-contrastntexture]: Sorgente darktable, ramo `master` al commit `bca8212f62713cbcc39ecb01a76502273427148c`, `src/iop/contrastntexture.c`: struct dei parametri, `description()`, `gui_init()`. Il file è assente nel tag `release-5.6.2`.
