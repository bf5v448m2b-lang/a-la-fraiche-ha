# Cool Spell (À la fraîche) for Home Assistant: automatic shutters and blinds against the heat, and when to open the windows

**English** · [Français](README.fr.md) · [Deutsch](docs/de/README.md) · [Nederlands](docs/nl/README.md) · [Italiano](docs/it/README.md) · [Español](docs/es/README.md) · [Polski](docs/pl/README.md)

<img src="custom_components/a_la_fraiche/brand/icon.png" width="128" alt="Icon: shutters closed by day, window open at night">

**Your shutters let the sun in when it helps and keep it out when the room is about to get too hot.**

The integration forecasts the temperature of each room over 48 hours, using the weather, the sun on each window and the heat already stored. Below your limit, the shutters stay open. If a room is about to exceed it, the integration closes the shutters it needs to, before the sun arrives. It reopens them once the sun has passed.

![The sun budget: with shutters open the room exceeds the limit, with the chosen shutters closed it stays below](docs/images/en/budget-soleil.svg)

- **No season to set.** In cold weather, the sun always comes in.
- **Your actions come first.** A shutter you touch is left alone for at least 2 hours.
- **Morning, evening, away**, your choice: open at your time, close after sunset, keep closed while you are away.
- **Every decision is explained**, in your language, with the forecast temperature.
- **When to open the windows, and until when.** At the time you choose, a forecast tells you when to open the windows and when to close them. It is only sent on evenings when this helps. Notifications then alert you at the right moment, backed by measurements. The sun protection never counts on open windows.

## What you need

- Home Assistant 2026.12 or newer.
- Motorized roller shutters, hinged shutters, blinds or shades, visible in Home Assistant. These pages call them all “shutters”.
- A weather service that provides hourly forecasts.
- Ideally, one thermometer per room.
- The glass area of your windows and their orientation: [the guide](docs/en/GUIDE.md) shows how to find them.

## Install

[![Open this repository in the Marketplace of your Home Assistant](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=bf5v448m2b-lang&repository=a-la-fraiche-ha&category=integration)

1. In **Settings, Marketplace**, add the repository from a link: `https://github.com/bf5v448m2b-lang/a-la-fraiche-ha`.
2. Install “Cool Spell (À la fraîche)”, then restart if Home Assistant asks you to.
3. Add it in **Settings, Devices & services**.

Does [Warm Spell](https://github.com/bf5v448m2b-lang/redoux-ha) already heat your house? Do not install Cool Spell as well: Warm Spell contains the same protection.

## The first days: simulation

At first, no shutters move. The **Cool Spell** page, in the sidebar, shows for each room what the integration would do. When the decisions look right to you, turn on **Live control**.

## Limits

- **Shutters are either open or closed.** No intermediate position, because of the wind.
- **Awnings, exterior venetian blinds and anything else the wind can damage are excluded.** The integration does not monitor the wind.
- It reduces the heat that comes in. During a long heat wave, the limit may be exceeded even with the shutters closed.
- Beta version: it has not yet been through a full summer in live control.

## Frequently asked questions

**How do I close my shutters or blinds automatically when it gets hot?**
Describe your rooms and their windows. The integration works out when the sun reaches each window. It closes the shutter or blind beforehand, only if the room is going to exceed your limit.

**How is this different from an automation that follows the sun?**
That kind of automation closes the shutters as soon as the sun hits the house. Here, the forecast room temperature decides: on a mild day, the light comes in.

**When should I open the windows at night to cool the house?**
A message tells you when to open them and when to close them, checked against your thermometers.

**Do I need an account or an online service?**
No. Everything is calculated in your home, inside Home Assistant.

## Documentation

- [The illustrated user guide](docs/en/GUIDE.md): install, set up notifications, describe the windows, use the pages.
- [How it works](docs/en/HOW_IT_WORKS.md): how decisions are made.
- [The changelog](CHANGELOG.md).

## License

[MIT](LICENSE): free to use, modify and share. It is provided without warranty.
