# Ombre e luci (shadows and highlights)

Il modulo **ombre e luci** (*shadows and highlights*) modifica la gamma tonale di ombre e alte luci aumentando il contrasto locale.[^manuale-shadows-and-highlights] Schiarisce le ombre e scurisce le alte luci in modo indipendente, usando un filtro di sfocatura per distinguere le aree.

!!! warning "Modulo legacy"
    Il manuale segnala che il modulo esegue sfocature nello spazio Lab, con possibili problemi quando i parametri sono spinti: aloni, alto contrasto locale nelle alte luci e spostamenti di tonalità verso il blu nelle ombre. Il manuale consiglia di usare invece il modulo **tone equalizer**.[^manuale-shadows-and-highlights]

## Scheda tecnica

| | |
|---|---|
| **Descrizione** | modifica la gamma tonale di ombre e alte luci aumentando il contrasto locale |
| **Scopo** | correttivo e creativo |
| **Ingresso** | lineare o non lineare, Lab, display-referred |
| **Elaborazione** | non lineare, Lab |
| **Uscita** | non lineare, Lab, display-referred |

Fonte: `description()` nel sorgente e manuale 5.6.[^src-shadhi][^manuale-shadows-and-highlights]

## Quando usarlo nel flusso scene-referred

Il modulo opera in Lab display-referred e quindi non appartiene al nucleo del flusso scene-referred. Per recuperare ombre e alte luci in modo moderno la scelta indicata dal manuale è **tone equalizer**, che agisce sulla luminanza in modo più controllabile ed evita gli artefatti tipici delle sfocature Lab.[^manuale-shadows-and-highlights] Ombre e luci può restare utile per interventi rapidi su immagini già in output display-referred, con parametri moderati.

## Parametri

Intervalli e default sono quelli del sorgente 5.6.2.[^src-shadhi]

| Parametro | Intervallo | Default | Descrizione |
|-----------|------------|---------|-------------|
| **shadows** | da -100 a 100 | 50 | Valori positivi schiariscono le ombre, negativi le scuriscono.[^src-shadhi][^manuale-shadows-and-highlights] |
| **highlights** | da -100 a 100 | -50 | Valori positivi schiariscono le alte luci, negativi le scuriscono.[^src-shadhi][^manuale-shadows-and-highlights] |
| **white point adjustment** | da -10 a 10 | 0 | Per impostazione predefinita il punto nero e il punto bianco restano invariati; uno spostamento negativo riporta nell'intervallo valori oltre il punto bianco (luminanza sopra 100).[^src-shadhi][^manuale-shadows-and-highlights] |
| **soften with** | gaussian / bilateral filter | bilateral filter | Filtro di sfocatura usato dall'algoritmo; il bilaterale è meno soggetto ad aloni.[^src-shadhi][^manuale-shadows-and-highlights] |
| **radius** | da 0,1 a 500 | 100 | Raggio del filtro: valori alti danno transizioni più morbide ma possibili aloni, valori bassi riducono gli aloni ma possono dare un aspetto artificiale.[^src-shadhi][^manuale-shadows-and-highlights] |
| **compress** | da 0% a 100% | 50% | Quanto l'effetto si estende ai mezzitoni. Valori alti lo limitano alle ombre e alle luci estreme; al 100% l'effetto non è visibile.[^src-shadhi][^manuale-shadows-and-highlights] |
| **shadows color adjustment** | da 0% a 100% | 100% | Correzione della saturazione sulle ombre schiarite.[^src-shadhi][^manuale-shadows-and-highlights] |
| **highlights color adjustment** | da 0% a 100% | 50% | Correzione della saturazione sulle alte luci scurite.[^src-shadhi][^manuale-shadows-and-highlights] |

## Note d'uso

- **Aloni**: se il filtro gaussiano genera aloni, prova il filtro bilaterale, che nel sorgente è anche il valore predefinito.[^src-shadhi][^manuale-shadows-and-highlights]
- **Colore nelle ombre**: il manuale indica che lasciare *shadows color adjustment* al valore predefinito è normalmente sicuro e dà un aumento di saturazione naturale sulle ombre.[^manuale-shadows-and-highlights]
- **Colore nelle alte luci**: spesso le alte luci non contengono informazione di colore sufficiente per risultare convincenti quando vengono scurite; il valore migliore dipende dall'immagine e il risultato può non essere pienamente soddisfacente.[^manuale-shadows-and-highlights]
- **Maschere**: il modulo supporta la fusione con maschere (blending).[^src-shadhi]

## Fonti

[^manuale-shadows-and-highlights]: Manuale utente darktable 5.6, sezione *shadows and highlights* (processing modules): https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/shadows-and-highlights/
[^src-shadhi]: Sorgente darktable 5.6.2, `src/iop/shadhi.c` (tag `release-5.6.2`): https://github.com/darktable-org/darktable/blob/release-5.6.2/src/iop/shadhi.c
