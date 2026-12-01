# Spektrafilm (spektrafilm)

Il modulo **spektrafilm** ricrea l'aspetto di una pellicola analogica stampata su carta da camera oscura. Non vuole sostituire [negadoctor](negadoctor.md): offre un approccio software per emulare lo sviluppo della pellicola in camera oscura.[^manuale-spektra]

Le emulazioni di pellicola più diffuse sono una «ricetta di colore» (una curva o una LUT ricavata fotografando una scena su pellicola). Spektrafilm funziona al contrario: parte da misure di laboratorio di cosa sono fatte pellicola e carta (sensibilità di ogni strato a ogni lunghezza d'onda, quantità di colorante prodotta) e simula passo per passo cosa succede fisicamente:[^manuale-spektra]

- la luce della scena espone i tre strati colore della pellicola;
- lo sviluppo trasforma l'esposizione in colorante, con gli strati che interferiscono tra loro come in una vasca reale;
- un ingranditore proietta la luce attraverso il negativo sulla carta;
- la carta si sviluppa a sua volta e la stampa finita viene scansionata.

Grana, alone (*halation*) e filtri di diffusione sono simulati come fenomeni fisici lungo il percorso. Poiché il modulo simula la luce, la stessa pellicola e carta rendono in modo diverso con luci diverse: luce al tungsteno e sole di mezzogiorno non differiscono solo per il bilanciamento del bianco.[^manuale-spektra] I dati di misura vengono dal progetto spektrafilm di Andrea Volpato.[^manuale-spektra]

!!! note "Disponibilità"
    Il modulo non è presente nel sorgente del tag `release-5.6.2`. La pagina segue il manuale 5.6; **intervalli e default dei cursori non sono verificati** e vengono riportati solo i valori citati nel testo del manuale.

## Scheda tecnica

| | |
|---|---|
| **Scopo** | creativo |
| **Ingresso** | lineare, RGB, scene-referred |
| **Elaborazione** | non lineare, RGB |
| **Uscita** | non lineare, RGB, display-referred |

Dati dal manuale 5.6.[^manuale-spektra]

!!! warning "È un tone mapper"
    Spektrafilm **prende il posto** di [filmic rgb](filmic-rgb.md), [sigmoid](sigmoid.md) o [AgX](agx.md): di norma per un'immagine ne usi uno solo. I moduli prima di spektrafilm lavorano in scene-referred, quelli dopo in display-referred. Per usarlo in ogni nuova modifica imposta *preferenze → processing → auto-apply pixel workflow defaults* su «scene-referred (spektrafilm)».[^manuale-spektra]

## Prima di cominciare: il pacchetto dati

Il modulo ha bisogno di un **pacchetto dati** (le misure di pellicole e carte) e senza non può renderizzare nulla. Se manca, mostra un solo pulsante che lo scarica; gli altri controlli compaiono a download finito. I pacchetti sono verificati con un checksum e salvati nella cartella dati di darktable, non nella cache, quindi sopravvivono alla pulizia della cache.[^manuale-spektra]

- **Posizione**: `darktable/spektrafilm/packs` nella cartella dati utente (`~/.local/share/darktable/spektrafilm/packs` su Linux e macOS, `%LOCALAPPDATA%\darktable\spektrafilm\packs` su Windows). Ogni pacchetto ha una sottocartella con il nome della sua identità (un hash esadecimale di 8 cifre).
- **Installazione manuale**: si può mettere un pacchetto direttamente in `darktable/spektrafilm` (un livello sopra `packs`); il modulo non sovrascrive quella cartella e il pacchetto lì ha la precedenza su quelli scaricati.
- **Le modifiche restano legate al pacchetto**: ogni modifica registra il pacchetto con cui è stata renderizzata per la prima volta. Installare un pacchetto più nuovo non cambia le modifiche esistenti; solo le nuove (o quelle in cui scegli un diverso metodo di *spectral upsampling*) usano il nuovo. Se il pacchetto manca, il modulo usa il più vicino installato, mostra un avviso e offre un pulsante per scaricare quello giusto.
- **Aggiornamenti**: nessun pacchetto viene scaricato in automatico. Usa *check for data pack updates* in fondo alla sezione *advanced* della scheda film.[^manuale-spektra]

## Iniziare in modo semplice

Basta scegliere la pellicola (*film stock*): tutto il resto ha già un valore sensato preso dalle misure di quella pellicola, e la carta segue la pellicola automaticamente. Le schede servono per la messa a punto.[^manuale-spektra]

## Intestazione (sempre visibile)

| Controllo | Descrizione |
|---|---|
| **film stock** | Pellicola da simulare |
| **print paper** | Carta su cui stampare. Su *auto* segue la carta prevista per la pellicola; se ne scegli una esplicita non cambia al cambio di pellicola. *none (scan the film)* mostra direttamente il negativo o la diapositiva sviluppati, e viene scelto da solo per diapositive e pellicole invertibili |
| **format** | Preset di formati (half-frame, 35mm, 6x6, 6x7, 6x9, 4x5, 8x10, Super 8, 16mm, Super 16, Super 35, VistaVision, 65mm 5-perf, IMAX 15-perf, custom) che imposta *frame long edge* |
| **frame long edge** | Larghezza reale del fotogramma simulato, in mm; disponibile solo con format = custom. È la scala fisica di riferimento: grana, diffusione, alone e DIR coupler risultano proporzionalmente più grandi su un formato piccolo, a pari dimensione di stampa |

## Scheda film

**Esposizione.** *film exposure* regola l'esposizione a livello di pellicola, in EV; a differenza del modulo *exposure* cambia quanta luce raggiunge la pellicola simulata, quindi oltre alla luminosità cambiano contrasto, colore e grana. *push/pull* simula uno scatto a sensibilità diversa dal valore nominale compensato in sviluppo (positivo = push); il manuale lo indica come approssimazione, perché dipende dallo sviluppo reale, che non è simulato.[^manuale-spektra]

**Chimica.** *development time* (solo Kodak Double-X ha misure per più tempi: 4, 5, 6,5, 9 e 12 minuti; per le altre pellicole il cursore è disattivato; 0 = sviluppo standard), *development gamma* (contrasto complessivo; 1,0 è normale), *fast layer gamma* e *slow layer gamma* (contrasto dello strato più sensibile e degli altri), *developer exhaustion* (esaurimento locale del rivelatore nelle zone molto esposte: le luci raggiungono un tetto; 0 lo disattiva).[^manuale-spektra]

**DIR coupler.** Mentre uno strato colore si sviluppa rilascia una sostanza che rallenta lo sviluppo negli strati vicini: da qui viene la saturazione della pellicola negativa a colori, e anche un aumento di definizione sui bordi.

- *DIR couplers*: forza complessiva; 1,0 corrisponde alla pellicola reale, 0 disattiva. Il cursore si ferma a 1,0 perché oltre non si può più risalire dalle curve misurate.
- *same-layer inhibition*: quanto ogni strato frena il proprio sviluppo (appiattisce il contrasto nel canale; utile per regolare contrasto locale e nitidezza).
- *interlayer inhibition*: quanto ogni strato frena gli altri due (è ciò che produce la saturazione).
- *inhibitor spread* (in millesimi di millimetro), *spread tail* e *tail weight*: quanto la sostanza si diffonde, e quanta ne viaggia lontano (0 elimina la coda).[^manuale-spektra]

**Diffusione.** Simula un filtro di diffusione davanti all'obiettivo. *enable diffusion filter*, *diffusion filter type* (black pro-mist: alone concentrato che tiene i neri profondi; glimmerglass: sottile, conserva la nitidezza; pro-mist: più ampio e pastello; cinebloom: velo largo che svanisce lentamente), *diffusion strength* (quanta luce finisce nell'alone; alza anche le ombre e abbassa il contrasto), *diffusion size*, *diffusion halo warmth* (positivo riscalda, negativo raffredda).[^manuale-spektra]

**Avanzate.**

- *spectral upsampling*: come il colore di un pixel diventa lo spettro di luce con cui si espone la pellicola. Un'immagine digitale registra tre colori, quindi lo spettro va ricostruito, e ogni metodo ne sceglie uno diverso: cambiare metodo cambia il rendering. Il metodo *hanatos2025* è quello originale; pacchetti nuovi ne possono aggiungere. Scegliere un metodo da un pacchetto più recente sposta la modifica su quel pacchetto.
- *bandwidth adaptation*: taglia gli estremi viola e rosso profondo della sensibilità; attivo di default e da lasciare attivo.
- *surface adaptation*: correzione di esposizione per colore, fino a due stop per luce molto colorata; disattivata di default.
- *gamut compression*: tiene i colori dentro il gamut del profilo di lavoro con due curve OkLCh (croma e luminosità, quest'ultima fa il roll-off delle luci). Disattivandola, i colori fuori gamut vengono tagliati più avanti nella pipeline, con possibili variazioni di tinta e senza roll-off: utile per vedere quali colori la simulazione spinge fuori gamut.
- *check for data pack updates*: vedi sopra.[^manuale-spektra]

## Scheda print

- **print exposure compensation**: quanto resta acceso l'ingranditore, in EV; positivo = stampa più scura. Con *auto print exposure* attivo sposta il risultato automatico.
- **auto print exposure**: compensa in automatico l'esposizione di stampa per i cambi di *film exposure*, come una stampatrice reale che punta a una densità costante. Con l'automatismo, *film exposure* non cambia più la luminosità complessiva, ma solo colore, contrasto e grana.[^manuale-spektra] Non fa nulla se la carta è *none (scan the film)*.
- **print gamma**: contrasto della stampa, ottenuto rimodellando la risposta della carta.
- **development time** (stampa): come quello della pellicola, ma separato; solo Kodak Print Film 2302 ha misure per più tempi (2, 3,5, 5, 7 e 9 minuti).
- **print gamma red / green / blue**: contrasto di ciascuno dei tre strati di colorante, in aggiunta al gamma complessivo; 1,0 lascia lo strato invariato. Serve a correggere un negativo i cui strati si sono sviluppati a contrasti diversi (*crossover*), cosa che la filtrazione non risolve.
- **filtration M / filtration Y**: filtri magenta e giallo dell'ingranditore, in unità Kodak CC rispetto al neutro: il bilanciamento di colore della stampa.
- **preflash**: breve pre-esposizione uniforme della carta attraverso la parte vuota della pellicola; porta densità dove l'esposizione principale è più debole, quindi ammorbidisce le luci e abbassa il contrasto. Ha filtri propri (*preflash M filter shift*, *preflash Y filter shift*).
- **print diffusion**: un secondo filtro di diffusione all'ingranditore, con gli stessi controlli (tipo, forza, dimensione, calore alone). Agisce sulla luce che attraversa il negativo, quindi il suo effetto è invertito: diffonde le zone scure della stampa verso le chiare, e il calore dell'alone si stampa nel colore complementare (positivo = alone ciano, negativo = giallo).[^manuale-spektra]

Diapositive e pellicole invertibili si guardano direttamente: la carta passa da sola a *none (scan the film)* e l'intera scheda print non ha effetto.[^manuale-spektra]

## Scheda grain

La grana nasce dai cristalli d'argento di cui è fatta l'immagine. Il modulo simula un'emulsione di quel tipo, sfoca insieme dettaglio e grana come fa una pellicola vera e poi ripristina la definizione dei bordi con la nitidezza della sezione *texture*. Per questo un'immagine con grana è un po' più morbida della stessa senza grana. Se la vuoi più nitida, abbassa *grain blur* o disattiva la grana.[^manuale-spektra]

- **enable grain**: attiva la simulazione.
- **emulsion** (ricostruisce i cristalli): *granularity* (dimensione dei cristalli rispetto al valore misurato per la pellicola; 1,0 = dato di targa; più alto = grana più grossa e più forte, come una pellicola più veloce), *grain strength* (quanto la grana sposta ciascun pixel; 1,0 = pellicola reale, 0 = disattivata; sulla diapositiva appare molto più debole perché nessuno stadio la amplifica, e il manuale suggerisce di alzare *granularity*; con clic destro si arriva fino a 8), *uniformity*, *sublayer particle scale*, *density floor*.
- **texture** (cambia solo come i cristalli sono disegnati alla dimensione di uscita): *grain blur* (scala su un raggio di riferimento di 0,89 pixel; dipende dalla dimensione di uscita: alzalo per grandi stampe), *dye cloud size*, *recovery radius* (raggio della nitidezza di recupero in pixel; 0 la disattiva) e gli altri controlli di recupero.[^manuale-spektra]

## Scheda halation

- **halation strength**: forza del bagliore riflesso; 1,0 corrisponde alla pellicola scelta, quindi varia molto da stock a stock: la maggior parte delle pellicole moderne ha uno strato che assorbe quella luce e ne mostra poca, mentre stock consumer come Kodak Gold 200 o UltraMax 400 brillano circa cinque volte più di Portra, Ektar o Vision3. Si trascina fino a 2, con clic destro fino a 8.
- **halation size**: quanto si espande il bagliore; 1,0 corrisponde alla pellicola.
- **highlight boost**: non fa parte dell'halation e non dipende da *enable halation and scatter*. Agisce sull'esposizione della pellicola prima che la luce si diffonda, quindi alimenta anche il filtro di diffusione. Schiarisce tutto sopra *boost protect*, così anche le luci clippate nel file originale generano bagliore (non riconosce il clipping come tale). In EV; 0 lo disattiva. Controlli: *boost range* (quanto rapidamente sale sopra la soglia) e *boost protect* (quanti stop sopra il grigio medio restano esclusi).[^manuale-spektra]

## Scheda scanner

Descrive come la stampa finita (o la pellicola stessa, con carta *none*) viene digitalizzata e in che condizioni viene guardata. Agisce sull'immagine finale, dopo tutto il resto.[^manuale-spektra]

- **Output**: *pre-compression boost* (schiarisce con attenzione a mezzitoni e luci, utile per portare i mezzitoni nel roll-off) e *post-compression scale* (scala l'immagine finita dopo il compressore di gamut; cambia solo il livello, come spostare il punto bianco di una curva).
- **Sharpness**: *scanner blur* (morbidezza dell'ottica dello scanner, in pixel; 0 la disattiva), *scanner sharpen radius*, *scanner sharpen strength* (0 la disattiva: utile se preferisci nitidezza successiva con [sharpen](sharpen.md) o [diffuse or sharpen](diffuse-sharpen.md)).
- **Glare**: *viewing glare* è un velo di luce ambiente sulla stampa, in percentuale; alza appena i neri più profondi. Non ha effetto con carta *none*.
- **Black and white point**: servono per la scansione di una diapositiva (che non raggiunge mai il massimo della densità e appare slavata finché non si impostano gli estremi; entrambe le correzioni si attivano da sole scegliendo una diapositiva) e per una stampa su carta negativa (correzioni disattivate di default). Sono disattivati per la scansione di un negativo e per una stampa su carta positiva. *black point correction* e *black level* (0 = nero pieno; sopra, i neri si alzano e l'immagine si ammorbidisce; sotto 0 le ombre più profonde si schiacciano), *white point correction* e *white level* (1 = bianco pieno; abbassarlo scurisce un po' anche le ombre, perché il grigio medio resta fermo).[^manuale-spektra]

## Domande frequenti

**Perché il tono non arriva al 100 % di bianco?** Le luci stanno sulla spalla delle curve di risposta di pellicola e carta: ulteriore esposizione produce sempre meno densità, quindi i toni più chiari si comprimono invece di tagliarsi di netto. Per risolvere: *pre-compression boost* o *post-compression scale* nella scheda scanner, i controlli di punto nero e bianco dello scanner, disattivare *gamut compression* (sezione advanced), o usare un'istanza di [tone curve](tone-curve.md) o [rgb levels](rgb-levels.md) dopo spektrafilm.[^manuale-spektra]

**Perché non arriva al 100 % di nero?** Le ombre stanno dove la curva di densità si appiattisce verso il massimo, e la luce ambiente riflessa dalla stampa (*viewing glare*) le solleva ancora. Per risolvere: provare altre carte (le pellicole da proiezione Kodak 2383 e 2393 arrivano a neri molto più profondi di qualsiasi carta), impostare il punto nero nella scheda scanner o usare tone curve / levels dopo il modulo.[^manuale-spektra]

**Come ottengo un aspetto digitale pulito?** Disattiva grana e halation. Emergeranno contrasti locali piuttosto duri dovuti ai DIR coupler: regolali con *same-layer inhibition* o *inhibitor spread*.[^manuale-spektra]

**Come controllo il contrasto?** Con i moduli prima o dopo spektrafilm, oppure con le opzioni del modulo: *push/pull* e *development gamma* nella scheda film, *print gamma* nella scheda print, la diffusione, il preflash e i controlli di punto nero e bianco dello scanner.[^manuale-spektra]

**Alcune carte danno stampe troppo scure o chiare con l'esposizione automatica.** Le pellicole da proiezione Kodak 2302, 2383 e 2393 hanno un intervallo di densità molto più ampio di qualsiasi carta e *auto print exposure* può sbagliare: correggi con *print exposure compensation* oppure lascia l'automatico disattivato.[^manuale-spektra]

## Fonti

[^manuale-spektra]: Manuale utente darktable 5.6, *Module reference → processing modules → spektrafilm* (§ 8.2.65). Dati di misura: progetto spektrafilm di Andrea Volpato.
