# Street photography in bianco e nero: workshop pratico

Il workflow per la street photography in bianco e nero in darktable {{ dt_version }} si basa su **controllo selettivo del contrasto tonale**, **gestione precisa della luminosità locale** e **preservazione del carattere “spontaneo” dell’immagine**, senza cadere in effetti artificiali o sovra-elaborati[^street-video-1][^bw-video]. A differenza della fotografia paesaggistica, qui il focus non è sulla gamma dinamica estrema, ma sulla **gerarchia visiva**: chi/che cosa guida lo sguardo, dove l’occhio si ferma, come la luce modella il soggetto nel caos urbano[^street-video-1].

!!! tip "Street ≠ paesaggio: priorità diverse"
    In street photography, i moduli più critici sono:  
    - `exposure` (per bilanciare luci/ombre *senza* appiattire)  
    - `color calibration` (per conversione B/N controllata)  
    - `local contrast` (per definire bordi e texture senza artefatti)  
    - `mask manager` (per mascherature rapide su volti, occhi, mani)  
    Non serve `dehaze`[^street-video-1][^bw-video]; il tone mapper (sigmoid, filmic o AgX) resta invece attivo, come in ogni flusso scene-referred.

## Panoramica del flusso di lavoro

Il workflow segue un ordine rigoroso, ispirato alle tecniche analogiche di dodging & burning e alla pratica del *“less is more”* tipica della street[^bw-video]:

<svg class="pipe" viewBox="0 0 900 226" role="img" aria-label="1. Duplicato + ritaglio compositivo → 2. Bilanciamento bianco + geometria → 3. Conversione B/N (color calibration) → 4. Contrasto globale (esposizione) → 5. Contrasto locale + maschere → 6. Nitidezza "><defs><marker id="pa-street1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path class="pipe-ah" d="M0 0L10 5L0 10z"/></marker></defs><rect class="pipe-box" x="10.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="144.0" y="47.4" text-anchor="middle">1. Duplicato +</text><text class="pipe-m" x="144.0" y="67.4" text-anchor="middle">ritaglio compositivo</text><rect class="pipe-box" x="316.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="450.0" y="47.4" text-anchor="middle">2. Bilanciamento</text><text class="pipe-m" x="450.0" y="67.4" text-anchor="middle">bianco + geometria</text><rect class="pipe-box" x="622.0" y="10" width="268.0" height="86" rx="10"/><text class="pipe-t" x="756.0" y="47.4" text-anchor="middle">3. Conversione B/N</text><text class="pipe-m" x="756.0" y="67.4" text-anchor="middle">(color calibration)</text><rect class="pipe-box" x="10.0" y="130" width="268.0" height="86" rx="10"/><text class="pipe-t" x="144.0" y="167.4" text-anchor="middle">4. Contrasto globale</text><text class="pipe-m" x="144.0" y="187.4" text-anchor="middle">(esposizione)</text><rect class="pipe-box" x="316.0" y="130" width="268.0" height="86" rx="10"/><text class="pipe-t" x="450.0" y="167.4" text-anchor="middle">5. Contrasto locale</text><text class="pipe-m" x="450.0" y="187.4" text-anchor="middle">+ maschere</text><rect class="pipe-box" x="622.0" y="130" width="268.0" height="86" rx="10"/><text class="pipe-t" x="756.0" y="167.4" text-anchor="middle">6. Nitidezza +</text><text class="pipe-m" x="756.0" y="187.4" text-anchor="middle">vignettatura</text><path class="pipe-arr" d="M278.0 53.0H314.0" marker-end="url(#pa-street1)"/><path class="pipe-arr" d="M584.0 53.0H620.0" marker-end="url(#pa-street1)"/><path class="pipe-arr" d="M756.0 96.0V113.0H144.0V128.0" marker-end="url(#pa-street1)"/><path class="pipe-arr" d="M278.0 173.0H314.0" marker-end="url(#pa-street1)"/><path class="pipe-arr" d="M584.0 173.0H620.0" marker-end="url(#pa-street1)"/></svg>

Questo ordine evita l’accumulo di artefatti: ad esempio, applicare `local contrast` *prima* della conversione B/N genera distorsioni cromatiche indesiderate[^bw-video]. Il modulo `color calibration` è usato **due volte**: una per il bilanciamento del bianco (tab *CAT*), una per la conversione (tab *gray*)[^street-video-1].

## Flusso di lavoro passo-passo

### Passo 1: Duplicato e ritaglio compositivo

Apri l’immagine RAW in modalità *lighttable*, selezionala e premi `Ctrl+D` per creare un duplicato. Questo preserva l’originale per eventuali revisioni[^street-video-1].

Usa il modulo `crop` per:
- Applicare un ritaglio artistico (es. formato 1:1 o 4:5 per enfatizzare la centralità del soggetto)
- Correggere lievi inclinazioni (massimo ±0.5° per mantenere l’impressione di spontaneità)
- Allineare linee guida orizzontali/verticali (marciapiedi, facciate) senza rigidità

> **Perché?** Un ritaglio preciso elimina distrazioni marginali e rafforza la narrazione visiva — fondamentale quando il soggetto è un dettaglio fugace (una mano, uno sguardo, un riflesso)[^street-video-1].

### Passo 2: Bilanciamento del bianco con color calibration

Attiva la prima istanza di `color calibration`. Vai alla scheda *CAT* e usa la pipetta sul grigio neutro più affidabile (es. marciapiede bagnato, muro chiaro, cielo uniforme). Se non disponibile, imposta manualmente:

| Parametro | Valore tipico | Osservazione |
|-----------|----------------|--------------|
| illuminant | Daylight (5500K) o Cloudy (6500K) | Evita Tungsten (<3500K): rende le scene urbane innaturalmente fredde[^street-video-1] |
| CAT | CAT16 | Preserva la relazione tonale tra zone chiare/scure meglio di Bradford[^manual-color-calibration] |

!!! warning "Non usare il bilanciamento automatico"
    Il bilanciamento automatico (`Auto WB`) spesso sbaglia su scene miste (ombra/luce diretta, insegne al neon, vetrine riflettenti). Preferisci la pipetta su una zona neutra o un valore manuale testato[^street-video-1].

### Passo 3: Conversione in bianco e nero con color calibration (seconda istanza)

Aggiungi una **seconda istanza** di `color calibration`. Rinominala `"BW conversion"` per chiarezza.

Vai alla scheda *gray* e imposta:

| Parametro | Valore | Perché |
|-----------|--------|--------|
| gray | ✅ abilitato | Attiva la modalità scala di grigi vera[^street-video-1] |
| normalize channels | ✅ abilitato | Garantisce che R, G, B contribuiscano equamente alla luminanza finale[^street-video-1] |
| input R / G / B | tutti a `0.000` | Partenza neutrale: ogni canale ha peso identico[^street-video-1] |

> **Osserva**: L’istogramma cambia forma — diventa un’unica curva concentrata (non tre curve separate RGB). Se rimangono picchi separati, `normalize channels` non è attivo o `gray` è disattivato[^street-video-1].

### Passo 4: Contrasto globale con esposizione e tone mapper

Mantieni il tone mapper di default (sigmoid, filmic o AgX): nel flusso scene-referred è indispensabile, altrimenti le alte luci clippano. Usa il modulo `exposure` per fissare la luminosità dei mezzitoni[^street-video-1][^bw-video]:

| Parametro | Valore tipico | Cosa osservare |
|-----------|----------------|------------------|
| exposure | da `-0.30` a `+0.80` EV | Regola solo per compensare l’esposizione iniziale — non per “creare” contrasto[^street-video-1] |
| black level correction | da `-0.0002` a `+0.0002` | Corregge leggeri offset del nero (es. ombre grigie invece che nere)[^street-video-1] |
| mode | `Manual` | Evita `Automatic`: troppo aggressivo su scene caotiche[^bw-video] |

!!! tip "Contrasto locale > contrasto globale per la street"
    Il `local contrast` agisce sulle transizioni medie (non sui dettagli fini né sulle zone omogenee), rendendo i volti, i tessuti e le superfici urbane immediatamente più incisivi — senza rischio di granulosità[^street-video-1].

### Passo 5: Contrasto locale selettivo con local contrast e maschere

Attiva `local contrast`. Questo modulo è **centrale** per la street: definisce il soggetto senza alterare lo sfondo caotico[^street-video-1].

| Parametro | Valore tipico | Quando usarlo |
|-----------|----------------|----------------|
| detail | sopra il default | Contrasto locale di base per tutta l’immagine[^street-video-1] |
| highlights | da regolare a vista | Per far risaltare occhi, capelli bagnati, superfici lucide[^street-video-1] |
| shadows | da regolare a vista | Per recuperare dettagli in ombre profonde (portoni, tunnel, sottopassaggi)[^street-video-1] |
| mid-tone range | `0.50` (default) | Più alto = più valori trattati come mezzitoni; più basso = più effetto su luci e ombre[^manual-local-contrast] |

> **Esempio pratico**: Su un ritratto di strada, aumenta `highlights` e `detail`. Poi applica una maschera circolare sull’occhio destro: l’iride diventa immediatamente più presente, senza toccare la pelle circostante[^street-video-1].

### Passo 6: Mascheratura avanzata con mask manager

Usa `mask manager` per interventi mirati:

1. Crea una nuova maschera → `Circle` → posiziona sul volto
2. Imposta `Opacity = 75%`, `Feather = 12%`, `Size = 38%`
3. Nell’istanza di `exposure` associata, regola:
   - `exposure = +0.25 EV` (per illuminare leggermente il volto)
   - per definire i contorni usa un’istanza di `local contrast` con la stessa maschera

> **Perché non usare `tone equalizer`?** È troppo fine per la street: richiede tempo e precisione che contrasta con la natura istantanea del genere. Le maschere geometriche (`Circle`, `Gradient`, `Path`) sono 5× più veloci e altrettanto efficaci[^street-video-1].

### Passo 7: Nitidezza e vignettatura finale

- **Nitidezza**: Usa `sharpen` (non `unsharp mask`). Imposta:
  - parti dai valori predefiniti (`radius` 2.0, `amount` 0.5, `threshold` 0.5): `amount` va da 0 a 2 e non è una percentuale
  - alza `amount` o abbassa `radius` solo se serve, giudicando al 100%
  - alza leggermente `threshold` se la nitidezza accentua il rumore dell'ISO alto, tipico della street[^manual-sharpen]

- **Vignettatura**: Usa `vignette` con:
  - `strength = -15%` (scurisce leggermente i bordi)
  - `scale = 75%` (interessa solo gli angoli, non il centro)
  - `shape = Round` (naturale, non artificiale)

!!! info "Vignettatura: strumento narrativo, non tecnico"
    Una vignettatura leggera guida l’occhio verso il centro — dove, nella street, accade l’azione. Non è un effetto “vintage”, ma una gerarchia visiva consapevole[^street-video-1].

## Parametri chiave per la street photography

| Modulo | Parametro | Range utile | Default | Note |
|--------|-----------|-------------|---------|------|
| `color calibration` (BW) | normalize channels | ✅ abilitato | disabilitato | Fondamentale per una conversione B/N fedele[^street-video-1] |
| `local contrast` | highlights | da regolare a vista | 50% | Priorità assoluta per occhi, capelli, superfici riflettenti[^street-video-1] |
| `mask manager` | Opacity (maschera circolare) | 60–85% | 75% | Valore ottimale per integrazione naturale[^street-video-1] |
| `sharpen` | threshold | poco sopra il default (0.5) | 1–2 | Limita l’amplificazione del rumore ad ISO alto: valori molto alti annullano la nitidezza[^manual-sharpen] |

## Consigli operativi

- **ISO alto?** Usa `denoise (profiled)` *prima* di `local contrast`, non dopo. Regola `strength` (default 1,0) in base all’ISO[^manual-denoise].  
- **Luci dure?** Evita `fill light` — preferisci una maschera `Gradient` su una zona d’ombra con `exposure = +0.40 EV`[^street-video-1].  
- **Sfondo caotico?** Non usare `background blur`: crea artefatti. Usa invece `local contrast` con `shadows` ridotto per “appiattire” leggermente lo sfondo senza sfocarlo[^street-video-1].  
- **Velocità:** Salva uno stile chiamato `"Street B/N Quick"` con i parametri base (`color calibration` in scheda *gray*, `local contrast` con `detail` aumentato) — applicalo con un click su nuove immagini[^street-video-1].

### Esempio: Maschera circolare su occhio con local contrast
*Da [Full b&w edits in darktable for street photography](https://www.youtube.com/watch?v=f9szYMJ9wYo) (timestamp 02:34)*  
1. Crea una maschera `Circle` centrata sull’iride destra  
2. Imposta `Opacity = 82%`, `Feather = 14%`, `Size = 28%`  
3. Nell’istanza di `local contrast` associata, aumenta `highlights` e `detail`  
4. Verifica che l’occhio risulti più definito senza alterare la pelle circostante[^street-video-1]

### Esempio: Controllo del nero con black level correction
*Da [Full b&w edits in darktable for street photography](https://www.youtube.com/watch?v=f9szYMJ9wYo) (timestamp 03:17)*  
1. Attiva `exposure`  
2. Regola `black level correction` fino a ottenere neri veri (non grigi) nelle ombre profonde  
3. Valore tipico osservato: `+0.00015` per immagini scattate in condizioni umide o nebbiose  
4. Conferma con l’istogramma: il picco sinistro deve toccare il bordo sinistro senza gap[^street-video-1]

### Esempio: Ritaglio 1:1 per enfasi compositiva
*Da [darktable Black&White photography](https://www.youtube.com/watch?v=efWVSR93m5k) (timestamp 04:08)*  
1. Attiva `crop`  
2. Imposta `Aspect ratio = 1:1`  
3. Allinea la linea orizzontale inferiore con il bordo del marciapiede  
4. Centra il volto del soggetto esattamente nel quadrato, lasciando 1/3 di spazio sopra la testa  
5. Valore di rotazione finale: `+0.27°` — sufficiente per correggere la prospettiva senza sembrare artificiale[^bw-video]

## Domande frequenti

### Problema: `color calibration` mostra ancora tre curve RGB dopo aver abilitato `gray`
La funzione `gray` non impone una conversione monochrome se `normalize channels` è disattivato. Abilitare entrambi i parametri è obbligatorio per ottenere una singola curva Luminance. Se il comportamento persiste, controlla che l’immagine non sia già stata flaggata come monochrome tramite demosaic passthrough[^manual-color-calibration].

### Problema: `local contrast` introduce artefatti ai bordi dei vestiti
Questo accade tipicamente con `detail` troppo alto su tessuti fini (lino, seta) o con `highlights` troppo alto su superfici lucide. Riduci `detail` e abbassa `highlights`; aggiungi una maschera `Path` lungo il contorno del capo per limitare l’effetto[^manual-local-contrast].

### Problema: maschera circolare troppo rigida su pelle anziana
L’eccessiva `Feather` (oltre 18%) causa perdita di definizione; una `Feather` troppo bassa (<8%) produce transizioni nette non naturali. Il valore ottimale per pelle rugosa è `12–14%`, combinato con `Opacity = 72%` e `Size = 35%`[^street-video-1].

## Risorse utili

- [Video tutorial completo: “Full b&w edits in darktable for street photography”](https://www.youtube.com/watch?v=f9szYMJ9wYo) — workflow reale su 3 immagini diverse[^street-video-1]  
- [Manuale ufficiale darktable: sezione `color calibration`](https://darktable.gitlab.io/doc/en/color_calibration.html) — spiegazione tecnica dei parametri B/N[^manual-color-calibration]  
- [Manuale ufficiale: `local contrast`](https://darktable.gitlab.io/doc/en/local_contrast.html) — comportamento del raggio e interazione con le maschere[^manual-local-contrast]  
- [Manuale ufficiale: sviluppo di immagini monocromatiche](https://docs.darktable.org/usermanual/development/en/guides-tutorials/monochrome/) — confronto tra approccio fisico (filmico) e percettivo (Lab)[^reference-monochrome]  

## Fonti

[^street-video-1]: [ENG] Full b&w edits in darktable for street photography, A Dabble in Photography, YouTube, 2026. URL: https://www.youtube.com/watch?v=f9szYMJ9wYo
[^bw-video]: [ENG] darktable Black&White photography, A Dabble in Photography, YouTube, 2026. URL: https://www.youtube.com/watch?v=efWVSR93m5k
[^manual-color-calibration]: darktable User Manual, “Color Calibration”, darktable.gitlab.io/doc/en/color_calibration.html
[^manual-local-contrast]: darktable User Manual, “Local Contrast”, darktable.gitlab.io/doc/en/local_contrast.html
[^manual-sharpen]: darktable User Manual, “Sharpen”, darktable.gitlab.io/doc/en/sharpen.html
[^manual-denoise]: darktable User Manual, “Denoise (profiled)”, darktable.gitlab.io/doc/en/denoise_profiled.html
[^reference-monochrome]: darktable user manual — developing monochrome images, docs.darktable.org/usermanual/development/en/guides-tutorials/monochrome/
