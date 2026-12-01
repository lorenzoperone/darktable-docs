# Passa-basso (lowpass)

Il modulo **lowpass** applica un filtro passa-basso (per esempio una sfocatura gaussiana) controllando contrasto e saturazione dell'uscita. È pensato per essere usato insieme a un metodo di fusione: il manuale suggerisce il preset *local contrast mask* con il metodo *overlay*.[^manuale-lowpass]

!!! warning "Modulo non più raccomandato"
    Il modulo esegue sfocature in Lab, con possibili effetti indesiderati, e non è più raccomandato. Il manuale indica il [contrast equalizer](contrast-equalizer.md) per la sfocatura e il [tone equalizer](tone-equalizer.md) per la compressione della gamma dinamica.[^manuale-lowpass]

## Scheda tecnica

| | |
|---|---|
| **Scopo** | creativo |
| **Ingresso** | lineare o non lineare, Lab, scene-referred |
| **Elaborazione** | frequenziale, Lab |
| **Uscita** | speciale, Lab, scene-referred |

Dati dal manuale 5.6.[^manuale-lowpass] Nel sorgente il modulo è nel gruppo *effetti* e supporta il blending.[^src-lowpass]

## Controlli

| Controllo | Intervallo | Default | Descrizione |
|---|---|---|---|
| **radius** | 0,1–500 | 10 | Raggio della sfocatura |
| **soften with** | gaussian blur · bilateral filter | gaussian blur | *gaussian blur* sfoca tutti i canali (L, a, b); *bilateral filter* sfoca solo il canale L preservando i bordi |
| **contrast** | −3…+3 | 1,0 | Valori assoluti più alti aumentano il contrasto, più bassi lo riducono; i negativi danno un'immagine negativa invertita; zero dà un piano neutro |
| **brightness** | −3…+3 | 0 | Negativo scurisce, positivo schiarisce |
| **saturation** | −3…+3 | 1,0 | Saturazione del colore. I valori negativi danno colori complementari (canali a/b invertiti); valori assoluti più alti aumentano la saturazione, più bassi la riducono; zero desatura completamente |

Descrizioni dal manuale;[^manuale-lowpass] intervalli e default dal sorgente di darktable 5.6.2.[^src-lowpass] Il modulo complementare è [highpass](highpass.md).

## Fonti

[^manuale-lowpass]: Manuale utente darktable 5.6, *Module reference → processing modules → lowpass* (§ 8.2.44).
[^src-lowpass]: darktable 5.6.2, `src/iop/lowpass.c`, tag `release-5.6.2`.
