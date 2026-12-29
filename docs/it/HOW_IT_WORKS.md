# Come vengono prese le decisioni

## Il budget di sole

Una stanza può ricevere una certa quantità di sole prima di superare il tuo limite. È il suo budget. È ampio quando fa fresco e nullo durante un'ondata di caldo.

![Il budget di sole: con le tapparelle aperte la stanza supera il limite, chiudendo quelle giuste resta sotto](../images/it/budget-soleil.svg)

A ogni calcolo, l'integrazione:

1. prevede la temperatura della stanza per le prossime 48 ore, con le tapparelle aperte;
2. lascia entrare il sole se il limite è rispettato;
3. altrimenti prova a chiudere, solo nel calcolo, una tapparella dopo l'altra, partendo da quella che evita più calore per ogni ora di penombra;
4. si ferma appena il limite è rispettato, o quando chiudere di più non serve quasi a nulla.

Guardare avanti di due giorni conta. Il calore accumulato oggi ci sarà ancora domani: alla vigilia di un'ondata di caldo, l'integrazione chiude prima di quanto richiederebbe la sola giornata in corso.

## Cosa entra nella previsione

- **Il sole**: la sua posizione, calcolata per il tuo luogo, l'orientamento della finestra, la sua superficie, la sua inclinazione, l'eventuale ostacolo.
- **Le nuvole**: la percentuale prevista. Se il tuo servizio meteo non la fornisce, viene ricavata dal tempo previsto.
- **Il vetro**: un normale doppio vetro lascia passare circa il 60% del sole. Con la tapparella chiusa, ne resta circa il 10%.
- **L'aria esterna**: le previsioni, corrette con il tuo termometro esterno per le prime ore.
- **La stanza**: la sua temperatura attuale e ciò che l'integrazione ha imparato su di essa.

### Le tue finestre: mai date per aperte

La previsione considera le finestre chiuse. Nessuno arieggia ogni notte, per tutta la notte e in ogni stanza: la protezione non ci fa mai affidamento.

Se hai arieggiato, i termometri lo mostrano. Il calcolo ne tiene conto dopo 5 minuti, stanza per stanza, e il sole può entrare più a lungo. Se poi la stanza si riscalda, la tapparella si chiude.

## Con tempo freddo

Se la temperatura esterna prevista è inferiore a 12 °C in media nelle prossime 48 ore, nessuna tapparella si chiude a causa del sole. Ogni raggio riduce il riscaldamento.

Questa regola non ha eccezioni. Una stanza molto vetrata può quindi superare il suo limite in una giornata fredda e soleggiata. Apri una finestra per qualche minuto o chiudi tu la tapparella: la tua scelta viene rispettata.

## Quando è previsto un grande caldo

La protezione punta a 1 °C in meno se, entro tre giorni, il meteo prevede una giornata a 30 °C, o due a 25 °C seguite da notti a 16 °C o più. Con la priorità **Fresco** è già così: non cambia nulla.

## Quando una tapparella si muove

L'integrazione ricalcola ogni 5 minuti e a ogni movimento di una tapparella.

| Situazione | Decisione |
|---|---|
| Il piano richiede la chiusura | Chiusura 30 minuti prima che arrivi il sole |
| Il sole non batte più sulla finestra | Riapertura |
| La chiusura non serve più ma il sole c'è ancora | Riapertura se il calcolo lo conferma per 60 minuti, e se restano almeno 60 minuti di sole |
| Il sole è tramontato | Nessuna riapertura prima del mattino, all'ora impostata in **Apertura non prima delle** |
| Muovi una tapparella | L'integrazione non la tocca per 2 ore |
| Riapri una tapparella che proteggeva la stanza | Resta aperta finché il sole non avrà lasciato la finestra |

Senza l'apertura del mattino, l'integrazione riapre solo le tapparelle che ha chiuso. Se tu o un altro sistema ne richiudete una, resta chiusa.

Per risparmiare i motori, una tapparella aspetta 20 minuti tra un movimento e l'altro e si muove al massimo 6 volte al giorno su comando dell'integrazione.

## Quando manca un'informazione

| Cosa manca | Cosa fa l'integrazione |
|---|---|
| Il termometro di una stanza, che non risponde o è bloccato da 6 ore | Prende l'ultima misura, se ha meno di 24 ore, altrimenti la media delle altre stanze, altrimenti una stima in base al meteo. Il motivo mostrato lo dice |
| Le previsioni | Le ultime ricevute valgono 6 ore. Poi nessuna nuova chiusura. Dopo 3 ore compare una riparazione |
| Una tapparella non disponibile o in movimento | Aspetta |
| Una tapparella che non esegue il comando entro 3 minuti | Un solo nuovo tentativo, poi una riparazione |

## Cosa impara l'integrazione

All'inizio stima ogni stanza in base alla sua superficie e alla sua inerzia termica. Poi, ogni tre ore, confronta la temperatura misurata con la sua previsione. Corregge tre valori:

- la velocità con cui la stanza segue la temperatura esterna;
- il riscaldamento causato dal sole che entra;
- il calore portato dagli occupanti e dagli apparecchi.

Servono alcune settimane di tempo mite o caldo. Le misure più vecchie contano sempre meno.

Se cambi una finestra, la superficie della stanza o la sua inerzia termica, l'apprendimento di quella stanza riparte da zero.

## Cosa non impara

- **Nulla quando il riscaldamento può essere in funzione.** Se la media esterna nelle 24 ore è inferiore a 14 °C, le misure vengono scartate.
- **Le finestre aperte.** Le misure prese quando è consigliato arieggiare vengono scartate, come ogni variazione troppo lontana dalla previsione. Una finestra poco aperta può passare inosservata.
- **Le tue abitudini.** Non indovina né i tuoi orari né le tue preferenze. Il limite e la priorità restano una tua scelta.
- **Le tue misure.** Una superficie o un orientamento sbagliati non vengono corretti. Per verificare l'orientamento, guarda a che ora il sole arriva sul vetro.
- **I climatizzatori.** Indicali in **Configura**: le misure prese quando sono in funzione vengono scartate.

## Arieggiare al momento giusto

Chiudere le tapparelle tiene il calore fuori. Per smaltire quello che è già entrato, bisogna aprire le finestre quando l'aria esterna è più fresca.

L'integrazione consiglia di aprire quando sono vere due condizioni: la stanza è calda o lo sarà, e fuori ci sono almeno 2 °C in meno. Consiglia di richiudere quando l'aria esterna diventa quasi calda quanto la stanza.

### Arieggiare di notte

L'integrazione calcola una fascia oraria per tutta la casa: dall'ora in cui l'aria esterna rinfresca una prima stanza fino a quella in cui la riscalderebbe.

1. **La previsione, la sera alle 21:00** (regolabile dalle 17:00 alle 23:00), indica l'ora di apertura e l'ora di chiusura, anche in piena notte. Dice anche quanto si rinfresca la casa se apri quando vai a letto, e quanto si riscalda se richiudi solo alle 7:00. Se la notte resta troppo calda, consiglia di tenere chiuso.
2. **L'avviso per aprire** parte dopo una verifica: due misure a 10 minuti di distanza devono mostrare almeno 2 °C in meno fuori. Senza termometro esterno si usa il meteo, e servono 3 °C.
3. **L'avviso per richiudere** parte 30 minuti prima della fine, o ancora prima se l'aria si riscalda più in fretta del previsto.

Scegli tu le ore in cui queste notifiche sono disattivate. Dopo un'ora di ritardo, un messaggio dice «Non ancora». Una fascia oraria che comincia prima della previsione viene annunciata 30 minuti prima. Se un orario cambia di almeno 30 minuti nell'ora che segue la previsione, ricevi una sola correzione.

Se non arieggi una stanza per quattro notti consigliate di fila, quella stanza non conta più per gli orari e non viene più citata. Torna a contare appena le sue misure mostrano che è stata arieggiata.

### Anticipare il grande caldo

I consigli per arieggiare usano le previsioni a 7 giorni, se il tuo servizio meteo le fornisce. Quando una stanza supererà il tuo limite tra qualche giorno, l'integrazione calcola quanto le resterà del fresco di questa notte. Se ne resta almeno 0,5 °C, consiglia di arieggiare fin da ora e lo dice.

Una casa con inerzia pesante può essere arieggiata anche diverse notti prima. Una casa con inerzia leggera avrebbe perso tutto il fresco: la pagina annuncia il caldo e dice che è troppo presto.

Con **Anticipa il grande caldo** spento, i consigli usano le previsioni a 48 ore, come le tapparelle.

**Climatizzatori.** Nessun consiglio di aprire quando sono in funzione, né nelle 12 ore successive. Se avevi ricevuto degli orari per arieggiare, un messaggio ti dice di tenere chiuse le finestre.

L'integrazione segnala pioggia, temporali e vento forte previsti. Il rumore e il rischio di intrusione li valuti tu.

## Mattino, sera e assenza

Funzioni facoltative. Mattino e sera: zone giorno e notte. L'assenza ha la precedenza sul resto, poi le tue scelte vengono rispettate per 2 ore.

| Funzione | Regola |
|---|---|
| Mattino | Una volta al giorno, nelle 2 ore che seguono l'ora impostata, a sole sorto. Non se hai mosso quella tapparella dopo le 4:00 |
| Sera | Una volta al giorno, nelle 2 ore che seguono l'ora di chiusura. Una tapparella chiusa per la sera non viene riaperta prima del giorno dopo |
| Assenza | Le tapparelle della zona assenza si chiudono. Al rientro, quelle che ha chiuso si riaprono, di giorno e dopo l'ora impostata |

Una tapparella comandata da Home Assistant non dimostra che qualcuno è passato.

Una persona con posizione sconosciuta conta come presente.

## L'isolamento notturno

Questa funzione è spenta all'inizio. Quando la media prevista è inferiore a 12 °C, chiude le tapparelle 30 minuti dopo il tramonto per conservare il calore. Le riapre all'alba, non prima dell'ora che hai impostato. Riapre solo ciò che ha chiuso.

## Con Disgelo

Le due integrazioni si comunicano i propri comandi. Un movimento comandato dall'una non viene mai scambiato dall'altra per un movimento fatto da te.

Quando **Modalità reale** è attiva qui, Disgelo non protegge più queste tapparelle dal sole. Disgelo gestisce il mattino, la sera e le assenze: non attivare queste funzioni qui.

## Cosa non gestisce

- Le tende da sole, i frangisole e tutto ciò che teme il vento.
- Le posizioni intermedie: una tapparella chiusa a metà fa presa al vento.
- Gli scenari della vita quotidiana: sveglia, cinema, partenza per le vacanze programmata.
- Il comando dei climatizzatori e dei ventilatori.
