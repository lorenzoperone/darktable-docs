# Composite (composite)

Il modulo **composite** sovrappone all'immagine in lavorazione **un'altra immagine già elaborata**, trascinata dalla filmstrip. L'immagine sovrapposta si può ruotare, scalare, allineare e spostare, e se ne regola l'opacità[^manuale-composite].

Nel codice il modulo è `overlay.c`; è nel gruppo *effetti* e supporta la fusione con maschere (sezione *blending* in fondo al modulo)[^src-overlay].

!!! warning "Non è un modulo di fusione a livelli"
    Composite non ha cursori propri per blend mode, opacità di primo piano/sfondo o maschere: i suoi controlli sono quelli elencati sotto. Per effetti come Orton o Dragan serve un'immagine già preparata a parte (tipicamente un duplicato) da trascinare nel riquadro. Per un glow semplice, in un solo modulo, vedi [soften](soften.md).

## Scheda tecnica

| | |
|---|---|
| **Scopo** | correttivo e creativo |
| **Input / elaborazione / output** | lineare, RGB, scene-referred |
| **Gruppo** | effetti |

## Come si usa

1. Prepara e porta a termine la modifica dell'immagine da sovrapporre (di solito un duplicato dell'originale).
2. Apri nella darkroom l'immagine di destinazione e attiva composite.
3. Trascina l'immagine dalla filmstrip nel riquadro **drop image from filmstrip here**.
4. Regola opacità, rotazione, scala, allineamento e spostamento[^manuale-composite].

Se la foto sovrapposta viene tolta dalla collezione e reimportata, darktable cerca di ritrovarla dal percorso del file; se non la trova, il riquadro mostra nel tooltip che l'immagine manca dal database[^src-overlay].

## Limiti da conoscere

- **Pixelpipe parziale.** Dell'immagine sovrapposta viene calcolata solo la parte della pixelpipe *fino al modulo composite*. Se vuoi includere moduli successivi, sposta prima composite dentro l'immagine da sovrapporre, completa lì la modifica e solo dopo trascinala sull'immagine di destinazione[^manuale-composite].
- **8 bit.** L'immagine sovrapposta entra con soli 8 bit per pixel, non in virgola mobile. Modifiche pesanti *dopo* composite possono produrre banding: fai il più possibile prima del modulo e, se compare banding, sposta composite dopo `output color profile`[^manuale-composite].
- **Prestazioni.** Darktable elabora due immagini: evita modifiche pesanti su entrambe[^manuale-composite].

## Controlli

| Controllo | Intervallo | Default | Descrizione |
|---|---|---|---|
| **drop image from filmstrip here** | — | — | Riquadro in cui trascinare l'immagine da sovrapporre |
| **opacity** | 0–100 % | 100 % | Opacità dell'immagine sovrapposta |
| **rotation** | −180°…+180° | 0° | Rotazione attorno al punto di allineamento; il segno mostrato dal cursore è invertito rispetto al valore interno |
| **scale** | 1–500 % (cursore fino a 100 %) | 100 % | Dimensione dell'immagine sovrapposta |
| **scale on** | image · larger border · smaller border · height · advanced options | image | Riferimento su cui basare la scala |
| **alignment** | griglia 3×3 | centro | Punto dell'immagine di destinazione a cui allineare la sovrapposizione |
| **x offset** / **y offset** | −1,000…+1,000 | 0 | Spostamento orizzontale/verticale, in frazione della dimensione di riferimento |

I valori vengono dal sorgente di darktable 5.6.2[^src-overlay]. I nomi del manuale per i controlli sono quelli in tabella[^manuale-composite].

### Opzioni di *scale on*

I primi quattro valori scalano l'immagine sovrapposta rispetto all'immagine di destinazione come indicato dal tooltip del modulo: **image** (all'intera immagine), **larger border** (lato maggiore rispetto al lato maggiore), **smaller border** (lato maggiore rispetto al lato minore), **height** (altezza rispetto all'altezza). Con **advanced options** compaiono due menu aggiuntivi: uno sceglie la dimensione dell'immagine di destinazione di riferimento (*image width*, *image height*, *larger image border*, *smaller image border*), l'altro la dimensione della sovrapposizione da scalare (*marker width* o *marker height*)[^src-overlay].

## Idee d'uso

- **Doppia esposizione o texture:** sovrapponi un'altra foto già sviluppata e regola opacità, scala e posizione.
- **Effetti Orton e Dragan:** si costruiscono preparando a parte un duplicato (sfocato, invertito, ecc.) e trascinandolo qui. I parametri esatti di questi effetti non sono documentati nel manuale e non sono stati verificati: usa il workshop come punto di partenza e confronta il risultato a occhio.
- **Marcatori e loghi:** per filigrane da file SVG o testo usa [watermark](watermark.md), pensato per questo.

## Fonti

[^manuale-composite]: darktable 5.6 user manual, *Module reference → processing modules → composite* (§ 8.2.20).
[^src-overlay]: darktable 5.6.2, `src/iop/overlay.c` (parametri `$MIN/$MAX/$DEFAULT`, tooltip, calcolo di allineamento e offset), tag `release-5.6.2`.
