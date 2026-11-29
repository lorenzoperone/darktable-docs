# Mappatura dei colori (color mapping)

Il modulo **Color Mapping** è uno strumento creativo per trasferire il "look and feel" cromatica di un'immagine (sorgente) a un'altra (target). Il modulo esegue un'analisi statistica delle caratteristiche del colore di entrambe le immagini, creando una mappatura basata su cluster di colori dominanti[^manual-color-mapping].

!!! info "Posizione nella pipeline"
    Questo modulo si trova nella prima parte della pixelpipe di elaborazione. Ciò significa che puoi rifinire i colori in un secondo momento utilizzando moduli successivi nella pipeline[^manual-color-mapping].

## Panoramica

Il funzionamento di **Color Mapping** si basa sull'analisi e l'accoppiamento di gruppi di colori (cluster):

1.  **Analisi Sorgente**: Il modulo analizza l'immagine di riferimento e genera una serie di cluster cromatici, visualizzati come swatches che mostrano il valore medio del colore circondato da varianti che indicano la varianza all'interno di quel cluster. I cluster sono ordinati in base al loro peso (il numero di pixel che contribuiscono a ciascuno di essi)[^manual-color-mapping].
2.  **Analisi Target**: Viene eseguita la stessa analisi statistica sull'immagine che si desidera modificare[^manual-color-mapping].
3.  **Mappatura Automatica**: Una volta che entrambi i set di cluster sono acquisiti, il modulo applica automaticamente una mappatura dei colori dalla sorgente al target[^manual-color-mapping].

!!! warning "Effetto predefinito"
    Con le impostazioni predefinite, l'effetto complessivo è piuttosto esagerato[^manual-color-mapping].

## Flusso di lavoro consigliato

L'utilizzo di questo modulo richiede un passaggio tra due immagini diverse nella vista Darkroom. Il processo si articola in due fasi principali[^manual-color-mapping]:

### Passo 1: Acquisizione della Sorgente

1.  Apri l'immagine di riferimento (quella con i colori che vuoi copiare) nella vista **Darkroom**.
2.  Clicca sul pulsante **acquire as source**.
3.  Attendi alcuni secondi: l'elaborazione richiede qualche secondo, durante il quale l'interfaccia grafica non risponde[^manual-color-mapping].
4.  I cluster generati appariranno nell'area *source clusters*.

### Passo 2: Acquisizione del Target e Regolazione

1.  Apri l'immagine su cui vuoi applicare il look.
2.  I cluster sorgente raccolti in precedenza dovrebbero essere memorizzati; se non sono ancora visibili, clicca il pulsante **reset** del modulo[^manual-color-mapping].
3.  Clicca il pulsante **acquire as target**. Verrà generato l'insieme di cluster per l'immagine corrente; quando entrambi gli insiemi sono disponibili, la mappatura viene applicata automaticamente all'immagine target[^manual-color-mapping].
4.  Regola l'intensità dell'effetto usando i parametri descritti sotto o le modalità di fusione.

## Parametri principali

| Parametro | Descrizione | Comportamento |
|-----------|-------------|---------------|
| **acquire as source** | Pulsante per analizzare l'immagine di riferimento | Genera i cluster sorgente. L'elaborazione richiede qualche secondo, durante il quale l'interfaccia non risponde[^manual-color-mapping]. |
| **acquire as target** | Pulsante per analizzare l'immagine da modificare | Genera i cluster target e applica la mappatura automatica[^manual-color-mapping]. |
| **number of clusters** | Numero di gruppi cromatici da calcolare | Dovrebbe corrispondere approssimativamente al numero di colori dominanti nell'immagine. La natura casuale del campionamento statistico può produrre risultati diversi a ogni acquisizione, specialmente con un numero elevato di cluster o palette complesse. Se modifichi questo valore, tutti i cluster acquisiti vengono resettati e vanno acquisiti di nuovo[^manual-color-mapping]. |
| **color dominance** | Logica di associazione tra cluster sorgente e target | Al valore minimo, la mappatura si basa sulla **prossimità dei colori** (effetto sottile). Al valore massimo, si basa sul **peso relativo** dei cluster (i colori dominanti della sorgente mappano su quelli dominanti del target, effetto molto forte)[^manual-color-mapping]. |
| **histogram equalization** | Modifica del contrasto del target | Fa corrispondere l'istogramma dell'immagine target con quello della sorgente. Lo slider controlla l'estensione di questa equalizzazione[^manual-color-mapping]. |

## Consigli

!!! tip "Addolcire l'effetto"
    Poiché l'effetto di default è piuttosto esagerato, puoi utilizzare la modalità di fusione **normal** in combinazione con lo slider **opacity** per attenuare l'impatto della mappatura cromatica[^manual-color-mapping].

!!! tip "Costanza dei risultati"
    A causa del campionamento casuale usato per generare i cluster, potresti ottenere risultati leggermente diversi se premi più volte "acquire as source" o "acquire as target", specialmente se hai impostato un alto numero di cluster[^manual-color-mapping].

## Risorse

- Documentazione ufficiale darktable: [color mapping](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-mapping/)

## Fonti

[^manual-color-mapping]: darktable user manual - color mapping. https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/color-mapping/
