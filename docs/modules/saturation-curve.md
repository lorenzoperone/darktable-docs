# Curva di saturazione (saturation curve)

Il modulo **saturation curve** rimappa **saturazione** e **brillanza** con due curve modificabili, ciascuna in funzione del proprio valore di ingresso. A differenza di un cursore di saturazione o vibranza globale, ogni curva permette di decidere quanta correzione applicare in ogni punto dell'intervallo di saturazione: per esempio proteggere i colori già vividi e aumentare quelli quasi neutri, o il contrario.[^manuale-satcurve]

!!! note "Disponibilità"
    Il modulo non è presente nel sorgente del tag `release-5.6.2`. La pagina descrive i controlli come nel manuale 5.6; **intervalli e default dei cursori non sono verificati** e per questo non sono riportati.[^manuale-satcurve]

## Scheda tecnica

| | |
|---|---|
| **Scopo** | correttivo o creativo |
| **Ingresso** | lineare, RGB, scene-referred |
| **Elaborazione** | darktable UCS o JzAzBz, percettivo |
| **Uscita** | lineare, RGB, scene-referred |

Dati dal manuale 5.6.[^manuale-satcurve]

## Come funziona

Ogni pixel RGB viene convertito in uno spazio percettivo e ridotto a due numeri: un angolo di tinta e una **saturazione normalizzata** tra 0 (neutro) e 1 (il limite del gamut per quella tinta e luminosità). Il valore normalizzato viene cercato sulle due curve, e le altezze della curva diventano fattori moltiplicativi applicati a tinta costante.[^manuale-satcurve]

Poiché la correzione dipende dalla saturazione di partenza del pixel e non da una maschera spaziale, la curva è «locale» rispetto al valore, non alla posizione (a meno di attivare il filtro guidato).[^manuale-satcurve]

I colori che dopo la correzione uscirebbero dal gamut di destinazione vengono compressi (*soft clip*) a tinta costante, invece di essere tagliati: questo consente correzioni più marcate senza posterizzazione. Il soft clip è applicato dopo la curva di saturazione e di nuovo dopo quella di brillanza.[^manuale-satcurve]

### Formula di saturazione

- **darktable UCS (2022)**: spazio progettato per la manipolazione della saturazione, tiene conto dell'effetto Helmholtz-Kohlrausch e include una gestione del gamut più accurata. È il valore predefinito e consigliato.
- **JzAzBz (2021)**: la formula originale; non tiene pienamente conto di quell'effetto e può comportarsi meno bene vicino al nero.

Cambiare formula cambia come si normalizza la saturazione, quindi cambia l'effetto dei nodi già impostati: dopo il cambio ricontrolla le curve. Passare a JzAzBz disattiva inoltre l'intera sezione del filtro guidato (le impostazioni restano memorizzate).[^manuale-satcurve]

## Controlli

Il modulo ha due schede (una per curva), una riga di controlli condivisi sotto il grafico e una sezione comprimibile per il filtro guidato.[^manuale-satcurve]

### Scheda saturation e scheda brilliance

- **saturation curve**: moltiplicatore di saturazione in uscita (asse y) contro saturazione normalizzata in ingresso (asse x). La curva predefinita è una linea piatta al 50 %, cioè moltiplicatore neutro: un nodo sopra la linea aumenta la saturazione in quel punto, sotto la diminuisce.
- **brilliance curve**: funziona allo stesso modo, ma agisce sulla brillanza, la dimensione percettiva che si comporta come una variazione di esposizione sensibile alla saturazione (combina uno spostamento di luminanza e di croma, ortogonale alla pura saturazione).

Le due curve sono sempre entrambe attive e si possono combinare; cambiare scheda non resetta l'altra.[^manuale-satcurve]

Interazioni con i nodi (valide per entrambe):

| Azione | Effetto |
|---|---|
| Clic sulla curva | Aggiunge un nodo |
| Trascina un nodo | Lo sposta |
| `Ctrl` + clic destro su un nodo | Lo riporta a neutro |
| Clic destro su un nodo | Lo rimuove (se i nodi sono più di due) |
| Doppio clic sul grafico | Reimposta la curva attiva |
| Rotella su un nodo selezionato | Ritocca il valore; con `Ctrl` passi più grandi |

Lo sfondo del grafico mostra un istogramma (compresso logaritmicamente) della distribuzione di saturazione dell'immagine, per vedere quali zone dell'intervallo sono popolate.[^manuale-satcurve]

### Controlli condivisi

- **color picker**: campiona la saturazione normalizzata nel punto scelto e la mostra come guida verticale sul grafico, utile per capire dove si colloca un soggetto (pelle, cielo). Legge sempre la saturazione grezza, non filtrata.
- **show saturation mask**: anteprima in scala di grigi della saturazione normalizzata usata per cercare le curve (più chiaro = più saturo). Mostra l'ingresso del modulo, non la correzione applicata.
- **saturation formula**: sceglie il modello di normalizzazione (vedi sopra). Non è pensata per essere cambiata spesso.

### Filtro guidato

Smussamento opzionale, attento ai bordi, del valore di saturazione con cui si cercano **entrambe** le curve. Disponibile solo con la formula darktable UCS. Non mescola l'immagine corretta con l'originale: un pixel passa sempre per intero dalle curve, cambia solo il punto della curva in cui viene valutato.[^manuale-satcurve]

| Controllo | Effetto |
|---|---|
| **use guided filter** | Attiva lo smussamento (disattivato di default). Riduce aloni e scalettature ai confini tra zone sature e neutre, soprattutto con curve aggressive |
| **filter radius** | Raggio, in pixel, dell'intorno per le statistiche locali. Più grande = smussamento più forte e ampio |
| **edge feathering** | Quanto il filtro segue i bordi: valori bassi mantengono bordi netti, alti danno transizioni più morbide |
| **protect near-neutrals** | Centro (in % dell'intervallo) di una zona vicino a saturazione zero esclusa dal filtro: i pixel sotto questa zona usano la saturazione grezza |
| **protection transition width** | Larghezza (in %) della rampa che porta dal valore grezzo a quello filtrato |
| **noise protection** | Attenua le correzioni dove il residuo del filtro sembra rumore e non un vero bordo di colore; agisce dopo la ricerca sulla curva, quindi non è visibile nella maschera |

Gli ultimi cinque controlli hanno effetto solo con *use guided filter* attivo. Il filtro aumenta il costo di calcolo in proporzione al raggio.[^manuale-satcurve]

## Flusso di lavoro

1. Usa il *color picker* su un soggetto (pelle, cielo) per vedere dove cade sul grafico.
2. Attiva brevemente la maschera di saturazione per capire quali parti dell'immagine corrispondono a quale tratto dell'asse x.
3. Aggiungi un nodo vicino alla posizione campionata e spostalo verso l'alto (più saturazione) o il basso (meno).
4. Aggiungi altri nodi per proteggere un'estremità, per esempio lasciando intatti i colori già vividi sul lato destro.
5. Passa alla scheda *brilliance* se i colori corretti hanno bisogno di un ritocco di luminanza/croma a tinta costante, spesso utile dopo un forte aumento di saturazione.
6. Se compaiono aloni o scalettature, attiva il filtro guidato.[^manuale-satcurve]

## Confronto con color balance rgb

Il manuale la presenta come complementare a [color balance rgb](color-balance-rgb.md): quest'ultimo applica un coefficiente percettivo di saturazione e brillanza, eventualmente diviso tra ombre, mezzitoni e luci con maschere di luminanza; saturation curve fa variare la correzione in funzione della saturazione del pixel, indipendentemente dalla luminanza. Si possono usare insieme.[^manuale-satcurve]

## Avvertenze

- Cambiare lo spazio colore di lavoro a metà modifica cambia il comportamento dei nodi esistenti (l'80 % del gamut in un profilo non coincide con l'80 % in un altro): ricontrolla le curve.
- La maschera di saturazione è uno strumento diagnostico, non un'anteprima del risultato.[^manuale-satcurve]

## Fonti

[^manuale-satcurve]: Manuale utente darktable 5.6, *Module reference → processing modules → saturation curve* (§ 8.2.59).
