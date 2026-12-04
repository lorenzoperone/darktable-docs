# Scorciatoie da tastiera

## Panoramica

darktable {{ dt_version }} permette di assegnare scorciatoie a *qualsiasi azione* dell'interfaccia: pulsanti, slider, moduli, cambio di vista e così via, anche con dispositivi di input come MIDI e controller di gioco[^manual-shortcuts]. Una scorciatoia può combinare tasti (con i soli modificatori `shift`, `ctrl` e `alt`), la rotella del mouse, il movimento del cursore e pressioni lunghe o ripetute (ad esempio `e double-press`)[^manual-shortcuts].

Un'azione applica un *effetto* a un *elemento* di un *widget*: per esempio `e` + rotella cambia il valore (effetto) dello slider dell'esposizione (elemento) del modulo *exposure* (widget)[^manual-shortcuts]. Una scorciatoia può essere collegata a una sola azione per vista, ma lo stesso tasto può fare cose diverse in lighttable e in darkroom[^manual-shortcuts].

Con più istanze dello stesso modulo, la regola che decide a quale istanza si applica la scorciatoia si imposta in `preferences > miscellaneous > shortcuts with multiple instances`[^manual-shortcuts-instances].

!!! note "Scorciatoie predefinite"
    Questa pagina riporta solo le scorciatoie predefinite documentate dal manuale utente di darktable {{ dt_version }}. L'elenco completo, compresi i tasti che hai personalizzato, è nella schermata di mappatura delle scorciatoie (`preferences > shortcuts`).

## Flusso di lavoro

1. **Fase 1 - Esplorazione.** Controlla le scorciatoie già assegnate nella schermata `preferences > shortcuts`.

2. **Fase 2 - Mappatura visuale** (la via consigliata dal manuale). Clicca sull'icona nel pannello superiore di qualsiasi vista, passa il mouse sul widget da controllare e premi il tasto da assegnare; per uno slider scorri anche la rotella o muovi il mouse. Il cursore indica cosa è possibile:
    - **icona con "+"**: il widget è mappabile e si può anche aggiungere al [pannello di accesso rapido](https://docs.darktable.org/usermanual/development/en/darkroom/organization/quick-access-panel/) con Ctrl+clic;
    - **icona senza segno**: il widget è mappabile ma non si può aggiungere all'accesso rapido;
    - **icona di divieto**: nessun widget mappabile sotto il cursore.

    Per cambiare la velocità predefinita di uno slider, scorri la rotella sopra lo slider mentre sei in modalità di mappatura visuale[^manual-shortcuts].

3. **Fase 3 - Schermata di mappatura.** Per un controllo più fine (elemento, effetto, istanza, azioni non visuali) clicca sul widget, o in un punto qualsiasi dello schermo, durante la mappatura visuale: si apre la schermata di mappatura[^manual-shortcuts].

!!! info "Opzione «load default shortcuts at startup»"
    In `preferences > miscellaneous > interface` l'opzione **load default shortcuts at startup** (default on) fa caricare prima le scorciatoie predefinite e poi quelle utente. Così i default si possono sovrascrivere con una nuova azione, ma non cancellare (verrebbero ricaricati al riavvio). Disattivandola si caricano solo le scorciatoie utente, ma non si ricevono le nuove scorciatoie aggiunte nelle versioni future finché non la riattivi[^manual-misc].

## Navigazione e pannelli

| Scorciatoia | Azione |
|-------------|--------|
| ++l++ | Passa alla vista lighttable[^manual-views] |
| ++d++ | Passa alla vista darkroom[^manual-views] |
| ++m++ / ++p++ / ++s++ / ++t++ | Passa a map / print / slideshow / tethering[^manual-views] |
| ++tab++ | Espande temporaneamente la vista centrale fino a riempire la finestra; premi di nuovo per tornare alla vista precedente[^manual-views] |
| ++f11++ | Attiva/disattiva lo schermo intero[^manual-views] |
| ++ctrl+shift+t++ | Mostra/nascondi il pannello superiore (tra l'immagine e il top banner)[^manual-views] |
| ++ctrl+shift+b++ | Mostra/nascondi il pannello inferiore (tra l'immagine e filmstrip/timeline, se mostrata)[^manual-views] |
| ++ctrl+shift+l++ | Mostra/nascondi il pannello sinistro[^manual-views] |
| ++ctrl+shift+r++ | Mostra/nascondi il pannello destro[^manual-views] |
| ++ctrl+f++ | Mostra/nascondi filmstrip/timeline[^manual-views] |
| ++ctrl+h++ | Mostra/nascondi il top banner[^manual-views] |
| ++b++ | Mostra/nascondi tutti i bordi e i controlli di collasso dei pannelli[^manual-views] |

## Lighttable

| Scorciatoia | Azione |
|-------------|--------|
| ++f1++ - ++f5++ | Aggiunge o rimuove un'etichetta colore (rosso, giallo, verde, blu, viola). L'etichetta viene aggiunta se *almeno una* delle immagini selezionate non ce l'ha, altrimenti viene rimossa[^manual-lighttable-keys] |
| ++0++ - ++5++ | Imposta la valutazione a stelle[^manual-lighttable-keys] |
| ++r++ | Scarta (reject) le immagini; premendo di nuovo ++r++ si annulla lo scarto[^manual-lighttable-keys][^manual-reject] |
| ++ctrl+d++ | Duplica le immagini[^manual-lighttable-keys] |
| ++ctrl+c++ / ++ctrl+v++ | Copia / incolla l'intera cronologia[^manual-lighttable-keys] |
| ++ctrl+shift+c++ / ++ctrl+shift+v++ | Copia / incolla selettivamente la cronologia[^manual-lighttable-keys] |
| ++w++ | Mentre il tasto è premuto, ingrandisce l'immagine corrente al massimo[^manual-lighttable-keys] |
| ++ctrl+w++ | Come ++w++, ma mostra anche le aree a fuoco[^manual-lighttable-keys] |
| ++f++ | Anteprima fissa (sticky preview): resta attiva senza tenere premuto ++w++; si può fare zoom e pan; ++f++ o ++esc++ per tornare alla vista precedente[^manual-lighttable-keys] |

## Darkroom

| Scorciatoia | Azione |
|-------------|--------|
| ++e++ | Imposta l'esposizione: dalla 5.4 è equivalente al clic destro sullo slider *exposure* (campo di inserimento del valore). Il tasto è registrato sullo slider in `exposure.c` (5.6.2). Valore consentito: da -18 a +18 EV (limiti hard), da -3 a +4 EV sul cursore (soft)[^manual-exposure][^exposure-src][^notes-54] |
| ++ctrl+b++ | Attiva/disattiva la modalità di color assessment (ISO 12646): l'immagine viene rimpicciolita con un bordo grigio medio spesso e un bordo bianco sottile[^manual-assessment] |
| ++shift+o++ | Attiva/disattiva l'avviso di raw sovraesposto (*raw overexposed warning*)[^manual-rawover] |
| ++ctrl+z++ / ++ctrl+y++ | Annulla / ripristina l'ultima modifica. Il manuale lo documenta per le modifiche alle forme delle maschere sul canvas e per gli spostamenti nella vista mappa; la profondità dell'annullamento in darkroom non è verificata[^manual-undo] |
| ++ctrl+shift+h++ | Mostra/nascondi il modulo scopes[^manual-scopes] |

## Maschere e slider

| Scorciatoia | Azione |
|-------------|--------|
| rotella sopra una forma | Aumenta dimensione, sfumatura (feather), opacità, durezza o curvatura della forma; l'opzione `scroll down to increase mask parameters` inverte il verso[^manual-masks] |
| ++shift++ + rotella (maschera a gradiente) | Comprime/espande la distanza tra le linee tratteggiate (opacità 100% e 0%) del gradiente[^manual-gradient] |
| rotella sopra uno slider | Cambia il valore. Con ++shift++ il passo aumenta di 10 volte, con ++ctrl++ diminuisce di 10 volte (moltiplicatori modificabili in `preferences > shortcuts`, velocità delle azioni fallback/value)[^manual-sliders] |
| doppio clic su uno slider | Ripristina il valore predefinito; Ctrl+doppio clic ripristina il valore dell'eventuale preset applicato automaticamente[^manual-sliders] |
| clic destro su uno slider | Apre il pop-up per il controllo fine e l'inserimento numerico[^manual-sliders] |

## Parametri delle scorciatoie

| Concetto | Descrizione |
|----------|-------------|
| **Widget / elemento / effetto** | L'azione applica un *effetto* a un *elemento* di un *widget*. Per esempio un pulsante può essere attivato come con un clic normale o come con Ctrl+clic; il valore di uno slider può essere modificato, aumentato/diminuito o ripristinato[^manual-shortcuts]. |
| **Elementi dei moduli** | Tutti i moduli hanno `show` (espande/comprime) e `reset`; i moduli di elaborazione hanno anche `enable` (accende/spegne), `focus` e `instance`; il tipo `presets` permette di scegliere azioni dal menu dei preset[^manual-shortcuts]. |
| **Selezione dell'istanza** | Con più istanze di un modulo valgono, nell'ordine: *prefer focused instance* (default on), *prefer expanded instances* (default off), *prefer enabled instances* (default off), *prefer unmasked instances* (default off), infine *selection order* (default «last instance»)[^manual-shortcuts-instances]. |
| **Fallback** | Con «enable fallbacks» attivo, tenere premuto Ctrl rallenta di un fattore 10 le regolazioni con la rotella[^manual-shortcuts]. |

## Consigli

- **Riserva le combinazioni Ctrl+lettera già in uso**: molte sono assegnate di default (per esempio ++ctrl+d++, ++ctrl+c++, ++ctrl+v++, ++ctrl+w++ in lighttable); una scorciatoia può essere collegata a una sola azione per vista, e se tenti di riassegnarne una esistente il sistema segnala il conflitto e chiede se sostituirla[^manual-shortcuts].
- **Controller MIDI**: il manuale descrive il supporto per controller MIDI come Arturia BeatStep, X-Touch Mini e Loupedeck/Loupedeck+. Il dispositivo si può escludere o ordinare con `preferences > miscellaneous > interface > order or exclude midi devices` (per esempio `BeatStep:63:16`; vedi la sezione sul supporto MIDI del manuale)[^manual-misc][^manual-midi].
- **Backup**: il file `shortcutsrc` nella cartella di configurazione contiene la configurazione delle scorciatoie.

## Fonti

[^manual-shortcuts]: Manuale utente di darktable 5.6, sezione «shortcuts» (preferenze).
[^manual-shortcuts-instances]: Manuale utente di darktable 5.6, sezione «miscellaneous > shortcuts with multiple instances».
[^manual-misc]: Manuale utente di darktable 5.6, sezione «miscellaneous > interface».
[^manual-views]: Manuale utente di darktable 5.6, panoramica dell'interfaccia (cambio di vista e visibilità dei pannelli).
[^manual-lighttable-keys]: Manuale utente di darktable 5.6, lighttable, sezione «keyboard shortcuts» e anteprima a schermo intero.
[^manual-reject]: Manuale utente di darktable 5.6, lighttable: «You can undo the rejection by clicking x or pressing R again».
[^manual-exposure]: Manuale utente di darktable 5.6, modulo *exposure* e sezione sugli slider (limiti soft da -3 a +4 EV, limiti hard da -18 a +18 EV).
[^exposure-src]: Sorgenti darktable 5.6.2, `src/iop/exposure.c` (`$MIN: -18.0 $MAX: 18.0`, soft range -3/+4, `dt_shortcut_register(... GDK_KEY_e ...)`).
[^notes-54]: Note di rilascio di darktable 5.4: «`e` - set exposure compensation (equivalent to right-clicking on the exposure slider)».
[^manual-assessment]: Manuale utente di darktable 5.6, sezione sul color assessment («Color assessment mode can also be toggled by pressing Ctrl+B»). Nella sezione «view-specific actions» lo stesso manuale usa `ctrl + b` come esempio per l'azione delle guide: verifica l'assegnazione effettiva nella schermata delle scorciatoie.
[^manual-rawover]: Manuale utente di darktable 5.6, sezione sulle azioni globali («the predefined shortcut `shift + O` is associated to `views/darkroom/raw overexposed/toggle`»).
[^manual-undo]: Manuale utente di darktable 5.6, sezioni sulla vista mappa e sulle forme delle maschere.
[^manual-scopes]: Manuale utente di darktable 5.6, modulo *scopes* («default Ctrl+Shift+H»).
[^manual-masks]: Manuale utente di darktable 5.6, preferenze «darkroom > scroll down to increase mask parameters».
[^manual-gradient]: Manuale utente di darktable 5.6, maschere disegnate, forma *gradient*.
[^manual-sliders]: Manuale utente di darktable 5.6, interazione con gli slider.
[^manual-midi]: Manuale utente di darktable 5.6, sezione sul supporto dei dispositivi MIDI.
