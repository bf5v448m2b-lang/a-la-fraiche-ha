# Frescura (À la fraîche) per Home Assistant: le tapparelle contro il caldo e l'ora giusta per arieggiare

[English](../../README.md) · [Français](../../README.fr.md) · [Deutsch](../de/README.md) · [Nederlands](../nl/README.md) · **Italiano** · [Español](../es/README.md) · [Polski](../pl/README.md)

<img src="../../custom_components/a_la_fraiche/brand/icon.png" width="128" alt="Icona: tapparelle chiuse di giorno, finestra aperta di notte">

**Le tue tapparelle lasciano entrare il sole quando serve e lo fermano quando la stanza sta per diventare troppo calda.**

L'integrazione prevede la temperatura di ogni stanza per le prossime 48 ore: meteo, sole su ogni finestra, calore già accumulato. Sotto il tuo limite, le tapparelle restano aperte. Se il limite sta per essere superato, chiude le tapparelle necessarie, prima che arrivi il sole. Le riapre quando il sole è passato.

![Il budget di sole: con le tapparelle aperte la stanza supera il limite, chiudendo quelle giuste resta sotto](../images/it/budget-soleil.svg)

- **Nessuna stagione da impostare.** Con il freddo, il sole entra sempre.
- **Le tue scelte hanno la precedenza.** Se muovi una tapparella, l'integrazione non la tocca per almeno 2 ore.
- **Mattino, sera, assenza**, a scelta: aprire all'ora che vuoi, chiudere dopo il tramonto, tenere chiuso quando sei fuori.
- **Ogni decisione è spiegata**, nella tua lingua, con la temperatura prevista.
- **Arieggiare all'ora giusta.** Nelle sere in cui serve, all'ora che hai scelto, una previsione dice quando aprire e quando richiudere le finestre. Poi le notifiche ti avvisano al momento giusto, dopo una verifica delle temperature. La protezione con le tapparelle non ci fa mai affidamento.

## Cosa ti serve

- Home Assistant 2026.12 o più recente.
- Tapparelle o persiane a battente motorizzate, visibili in Home Assistant.
- Un servizio meteo che fornisca previsioni ora per ora.
- Un termometro per stanza, di preferenza.
- La superficie dei vetri e il loro orientamento: [la guida](GUIDE.md) mostra come trovarli.

## Installare

[![Apri questo repository nel Marketplace del tuo Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=bf5v448m2b-lang&repository=a-la-fraiche-ha&category=integration)

1. In **Impostazioni, Marketplace**, aggiungi il repository da un link: `https://github.com/bf5v448m2b-lang/a-la-fraiche-ha`.
2. Installa «Cool Spell (À la fraîche)», poi riavvia se Home Assistant lo chiede.
3. Aggiungila in **Impostazioni, Dispositivi e servizi**.

[Disgelo](https://github.com/bf5v448m2b-lang/redoux-ha) riscalda già la tua casa? Non installare anche Frescura: Disgelo contiene già la stessa protezione.

## I primi giorni: simulazione

All'inizio nessuna tapparella si muove. La pagina **Frescura**, nella barra laterale, mostra per ogni stanza ciò che l'integrazione farebbe. Quando le decisioni ti sembrano giuste, attiva **Modalità reale**.

## Limiti

- **Tapparelle solo aperte o chiuse.** Nessuna posizione intermedia, a causa del vento.
- **Tende da sole, frangisole e tutto ciò che teme il vento sono esclusi.** L'integrazione non controlla il vento.
- Riduce il calore che entra. Durante una lunga ondata di caldo, il limite può essere superato anche con le tapparelle chiuse.
- Versione beta: non ha ancora affrontato un'estate intera in modalità reale.

## Domande frequenti

**Come chiudo le tapparelle in automatico quando fa caldo?**
Descrivi le tue finestre nella procedura guidata. L'integrazione calcola quando il sole arriva su ogni vetro. Chiude prima, solo se la stanza supererebbe il tuo limite.

**Che differenza c'è con un'automazione che segue il sole?**
Un'automazione chiude appena il sole tocca la facciata. Qui decide la temperatura prevista: in una giornata mite, la luce entra.

**Quando aprire le finestre di notte per rinfrescare la casa?**
Un messaggio indica l'ora per aprire e quella per richiudere, verificate con i tuoi termometri.

**Serve un account o un servizio online?**
No. Il calcolo avviene a casa tua, dentro Home Assistant.

## Documentazione

- [La guida illustrata](GUIDE.md): installare, impostare le notifiche, descrivere le finestre, usare le pagine.
- [Il funzionamento](HOW_IT_WORKS.md): come vengono prese le decisioni.
- [Il registro delle versioni](../../CHANGELOG.md).

## Licenza

[MIT](../../LICENSE): puoi usarla, modificarla e condividerla liberamente. Viene fornita senza garanzia.
