# Riduci rumore foto astronomiche (astrophoto denoise)

Il modulo **astrophoto denoise** rimuove il rumore di tipo Poisson preservando la struttura dell'immagine; il manuale lo descrive come particolarmente adatto all'astrofotografia.[^manuale-astro] Funziona per medie pesate: ogni pixel viene mediato con alcuni pixel vicini, e il peso di ciascuno dipende da quanto il suo intorno somiglia all'intorno del pixel da correggere. La somiglianza si misura su una *patch* di dimensione definita.[^manuale-astro]

Nel sorgente il modulo è `nlmeans.c` (algoritmo *non-local means*).[^src-nlmeans]

## Scheda tecnica

| | |
|---|---|
| **Scopo** | correttivo |
| **Ingresso** | non lineare, Lab, display-referred |
| **Elaborazione** | non lineare, Lab |
| **Uscita** | non lineare, Lab, display-referred |

Dati dal manuale 5.6.[^manuale-astro]

!!! warning "Rallenta la pixelpipe"
    Il denoising è un'operazione onerosa. Il manuale consiglia di attivare il modulo **tardi** nel flusso di lavoro.[^manuale-astro] Poiché lavora in Lab display-referred, nella pixelpipe sta dopo il tone mapper, non prima.

## Controlli

| Controllo | Intervallo | Default | Descrizione |
|---|---|---|---|
| **patch size** | 0–10 (cursore fino a 4) | 2 | Raggio della patch usata per valutare la somiglianza |
| **strength** | 0–100000 (cursore fino a 100) | 50 (mostrato con il simbolo %) | Forza della riduzione del rumore |
| **luma** | 0–100 % | 50 % | Quantità di riduzione sulla luminanza: sceglila con cura per non perdere troppa struttura |
| **chroma** | 0–100 % | 100 % | Quantità di riduzione sul colore: si può essere molto più aggressivi |

Intervalli e default vengono dal sorgente di darktable 5.6.2;[^src-nlmeans] le descrizioni dei controlli dal manuale.[^manuale-astro] *Patch size* e *strength* sono mostrati senza decimali; *luma* e *chroma* sono memorizzati come 0–1 e mostrati come percentuale.

## Come usarlo

1. Se puoi, parti da [denoise (profiled)](denoise.md), che è lo strumento di prima scelta per il rumore del sensore.
2. Attiva astrophoto denoise solo se resta rumore che il primo non elimina.
3. Tieni *chroma* alto: il rumore di colore si toglie con meno rischi.
4. Alza *luma* con prudenza, e controlla le zone di dettaglio fine al 100 %.
5. Per limitare l'effetto a una parte dell'immagine usa la maschera: il modulo supporta il blending.[^src-nlmeans]

Per ISO alti e scatti notturni vedi il [workshop lowlight](../workshop/lowlight.md).

## Fonti

[^manuale-astro]: Manuale utente darktable 5.6, *Module reference → processing modules → astrophoto denoise* (§ 8.2.2).
[^src-nlmeans]: darktable 5.6.2, `src/iop/nlmeans.c` (parametri `$MIN/$MAX/$DEFAULT`, `gui_init`), tag `release-5.6.2`.
