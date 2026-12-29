# Guida

Frescura chiude le tue tapparelle prima che il sole scaldi troppo la casa. Ti dice anche quando aprire le finestre per rinfrescarla.

![I cinque passi: installare, rispondere alla procedura guidata, descrivere le stanze, osservare, attivare la modalità reale](../images/it/parcours.svg)

## 1. Prima di cominciare

- **Prova le tue tapparelle.** Aprile e chiudile una per una da Home Assistant. Il loro stato deve cambiare sullo schermo.
- **Prendi un metro e la bussola del telefono.** Servono a descrivere le finestre.
- **Escludi ciò che teme il vento**: tende da sole e frangisole.

Disgelo riscalda già la tua casa? Non installare Frescura: Disgelo contiene la stessa protezione. La procedura guidata te lo ricorda e ti dice dove trovarla.

## 2. Rispondere alla procedura guidata: la casa

| Domanda | Cosa rispondere |
|---|---|
| Meteo | Un servizio meteo che fornisca previsioni **ora per ora**. La procedura guidata lo verifica |
| Temperatura massima | La stessa per tutta la casa: 25 °C all'inizio |
| Termometro esterno | Facoltativo. All'ombra, altrimenti segna una temperatura troppo alta. Se non risponde più, lo sostituisce il meteo |
| Sensore di nuvolosità | Facoltativo. Senza, basta il meteo |
| Climatizzatori | Proposti se ce ne sono. Nelle 12 ore dopo l'uso, nessun consiglio di aprire |
| Aggiungi una pagina nella barra laterale | Lascia spuntato: ci trovi un riassunto di tutta la casa |

## 3. Rispondere alla procedura guidata: le notifiche

![Una notte d'estate: la previsione alle 21:00, il messaggio per aprire alle 22:15, quello per richiudere alle 7:00](../images/it/soiree.svg)

I messaggi partono solo quando arieggiare è utile.

- **Previsione della sera**: indica in anticipo i due orari. Scegli tu quando riceverla, tra le 17:00 e le 23:00. Se bisogna aprire prima di quell'ora, arriva 30 minuti prima dell'apertura.
- **Notifica per aprire le finestre**: parte quando fuori fa davvero più fresco.
- **Notifica per richiudere le finestre**: parte 30 minuti prima dell'ora. Scompare dopo 2 ore.

Le ultime due sono a scelta: disattivata, standard o urgente. Una notifica **urgente** compare anche in modalità Full immersion.

![A seconda dell'ora: di notte le standard sono disattivate e le urgenti arrivano come standard](../images/it/heures-notifications.svg)

Nella pagina Impostazioni, ogni tipo ha il suo interruttore:

- **Attive** (campanella arancione): ricevi le notifiche a qualsiasi ora.
- **Limitate** (campanella blu con una Z): sono disattivate nelle ore indicate sotto.

All'inizio, entrambe sono limitate dalle 23:00 alle 7:00. Per le urgenti, ci sono altre due impostazioni:

- Il pulsante «+» aggiunge una seconda fascia oraria, per esempio durante il lavoro.
- **In queste ore, inviale come standard**: attivo all'inizio. Ricevi comunque un avviso, ma senza urgenza. Se è spento, non ricevi nulla.

## 4. Descrivere le stanze

Vai in **Impostazioni, Dispositivi e servizi, Frescura**. Scegli **Aggiungi una stanza**, una volta per ogni stanza.

| Domanda | Cosa rispondere |
|---|---|
| Nome della stanza | Quello che usi tu: «Soggiorno», «Camera» |
| Termometro | All'ombra, lontano da un vetro, da un radiatore e da un apparecchio che scalda |
| Area di Home Assistant | Lascia vuoto: viene presa quella con lo stesso nome, altrimenti quella del termometro |
| Superficie della stanza | In m² |
| Inerzia termica | Vedi sotto |

### Scegliere l'inerzia termica

L'inerzia termica dice se la stanza conserva a lungo il calore o il fresco. Guarda i materiali a contatto con l'aria della stanza.

| Scelta | La tua stanza |
|---|---|
| Leggera | Struttura in legno, sottotetto abitabile, cartongesso ovunque, parquet su travetti |
| Media | Muri con isolamento interno, pavimento in piastrelle |
| Pesante | Muri in pietra, mattoni o cemento senza isolante sul lato interno, massetto spesso |

Hai dei dubbi? Scegli «media».

## 5. Descrivere ogni finestra

![Misurare i vetri senza il telaio, poi leggere l'orientamento con la bussola, di fronte al vetro](../images/it/mesurer-fenetre.svg)

### Misurare il vetro

Misura solo il vetro, senza il telaio: larghezza × altezza, in metri. Somma i vetri di una stessa finestra. Un vetro di 50 cm per 120 cm fa 0,5 × 1,2 = 0,6 m².

Se hai solo le dimensioni della finestra con il telaio, moltiplica la sua superficie per 0,7.

### Trovare l'orientamento

Nella stanza, mettiti di fronte alla finestra e guarda fuori, dritto davanti a te. La direzione indicata dalla bussola è l'orientamento della finestra. Tieni il telefono lontano da metallo e tapparella, che falsano la misura.

Senza bussola, apri una mappa della tua strada con il nord in alto. Una finestra che dà verso il basso della mappa guarda a sud.

Scegli una delle 8 direzioni, oppure indica i gradi: nord 0, est 90, sud 180, ovest 270.

### In facciata o sul tetto

Scegli «Sul tetto» per una finestra inclinata. In estate riceve molto più sole di una finestra in facciata.

### Ostacolo (facoltativo)

- **Casa o alberi di fronte**: compila «Sole nascosto al di sotto di».
- **Balcone o sporgenza del tetto**: compila «Sole nascosto al di sopra di».

L'ostacolo si indica in gradi sopra l'orizzonte. Una casa di fronte il cui tetto supera di 4 m il centro della tua finestra, a 10 m di distanza, nasconde il sole sotto i 22° circa. Lascia vuoto se non sei sicuro.

### Comanda questa tapparella

Togli la spunta a questa casella per una tapparella che l'integrazione non deve mai muovere. Tiene comunque conto del sole che entra da questa finestra.

Una stessa tapparella può coprire più finestre di una stanza. Indica questa tapparella per ognuna: la decisione sarà una sola.

## 6. Osservare per qualche giorno

All'inizio, **Modalità reale** è spenta: nessuna tapparella si muove. Apri **Frescura** nella barra laterale.

![La pagina Impostazioni: lo stato e l'ultima decisione, le impostazioni principali, poi ogni stanza](../images/it/page-reglages.svg)

In una giornata di sole, controlla due cose:

- **La tapparella si chiuderebbe poco prima che il sole arrivi sul vetro.** Se no, correggi l'orientamento.
- **La massima prevista è vicina alla realtà**, con le tapparelle aperte. Migliora con le misure.

## 7. Attivare la modalità reale

1. Disattiva le automazioni che già chiudono queste tapparelle a causa del sole.
2. Attiva **Modalità reale**, in un giorno in cui sei in casa.

Puoi sempre muovere una tapparella di persona. In quel caso l'integrazione non la tocca per 2 ore o più.

## 8. Mattino, sera e assenza (facoltativo)

Queste funzioni sono nella pagina Impostazioni, spente all'inizio. Agiscono sulle tapparelle comandate, organizzate per zone, e restano in simulazione finché **Modalità reale** è spenta.

| Interruttore | Cosa fa |
|---|---|
| **Apertura del mattino** | Apre le tapparelle all'ora scelta, mai prima dell'alba |
| **Richiudi se c'è troppo sole** | Una tapparella aperta a mano al mattino si richiude una volta, dopo 20 minuti, se il sole scalda troppo. Se la riapri, resta aperta |
| **Chiusura della sera** | Chiude una volta per sera. Scegli quanti minuti **prima** o **dopo** il tramonto |
| **Solo se nessuno è passato** | La sera chiude solo se, dalle 4:00 del mattino, nessuna tapparella è stata mossa a mano e nessuna delle persone da seguire era in casa |
| **Sono assente** | Tiene chiuse le tapparelle della zona assenza fino al tuo rientro. **Termina in una data scelta**: l'assenza finisce da sola nel giorno e all'ora scelti |

- Una tapparella che hai mosso al mattino non viene aperta in automatico. Se il sole la farebbe richiudere subito, si apre quando il sole è passato.
- **Portefinestre:** per una tapparella che deve restare aperta quando esci, togli la spunta a **Comanda questa tapparella**. Non verrà mai chiusa.
- Una tapparella chiusa lascia passare meno aria: pensaci le sere in cui arieggi.

| Zona | Le sue tapparelle |
|---|---|
| **Zona giorno** | Si aprono al mattino all'ora della zona giorno, si chiudono la sera |
| **Zona notte** | Si aprono a un orario separato, si chiudono la sera |
| **Zona assenza** | Restano chiuse per tutta l'assenza. Le altre continuano come al solito |

All'inizio, le tapparelle delle stanze chiamate «camera» sono nella zona notte, le altre nella zona giorno, e tutte nella zona assenza. Per cambiare le zone o scegliere le persone da seguire: **Configura**, **Zone delle tapparelle e assenza**. Se hai scelto delle persone, risulti assente quando nessuna è in casa da 30 minuti.

Se Disgelo comanda già le tue tapparelle, lascia questi interruttori spenti.

## Ogni giorno

![La pagina Arieggiare: la prossima fascia oraria per aprire, poi il dettaglio di ogni stanza](../images/it/page-aeration.svg)

Arieggia quando puoi. Se non apri, la protezione con le tapparelle resta la stessa.

### Troppo buio o troppo caldo

- **Una tapparella si chiude troppo spesso?** Alza la temperatura di un grado, oppure scegli **Luce**.
- **La casa resta troppo calda?** Abbassa la temperatura, oppure scegli **Fresco**.

### Tutte le impostazioni

| Impostazione | Effetto |
|---|---|
| **Protezione solare** | Chiude e riapre le tapparelle secondo il budget di sole |
| **Priorità** | **Luce**: chiude meno, e tollera 1 °C sopra il tuo limite. **Equilibrio**: la scelta iniziale. **Fresco**: punta a 1 °C sotto il tuo limite |
| **Consigli per arieggiare** | Attiva o disattiva tutte le notifiche per arieggiare |
| **Anticipa il grande caldo** | Usa le previsioni a 7 giorni invece che a 48 ore, per arieggiare già nelle notti che precedono il caldo |
| **Ora della previsione** | Le 21:00 all'inizio |
| **Isolamento notturno** | Con il freddo, chiude la sera e riapre al mattino. Spento all'inizio |
| **Apertura non prima delle** | L'ora prima della quale nessuna tapparella viene aperta al mattino |
| **Apertura delle camere non prima delle** | La stessa, per le camere. Le 9:00 all'inizio |

## In caso di problemi

- **Una tapparella non si muove.** Leggi il motivo indicato per la stanza, poi controlla che **Modalità reale** sia attiva. Se hai mosso tu la tapparella, l'integrazione non la tocca per 2 ore o più.
- **Una riparazione segnala una tapparella.** Non ha raggiunto lo stato richiesto dopo due tentativi. Comandala da Home Assistant per controllare il motore e il collegamento.
- **Una riparazione segnala il meteo.** Le previsioni mancano da 3 ore. Controlla il servizio meteo. Senza previsioni non si chiude nessun'altra tapparella.
- **Non si chiude nulla anche se fuori si sta bene e dentro fa caldo.** Vedi [Con tempo freddo](HOW_IT_WORKS.md#con-tempo-freddo).
