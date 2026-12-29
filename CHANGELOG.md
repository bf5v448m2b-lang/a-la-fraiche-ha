# Changelog

## 0.4.0 (beta)

- **Seven languages**: English, French, German, Dutch, Italian, Spanish and Polish, for the pages, the messages and the documentation. Home Assistant's language decides.
- **Morning, evening and away**, your choice and off by default: opening at your time, closing after sunset, shutters closed while you are away. Shutters sorted into three groups: living area, bedrooms and away. Evening closing before or after sunset, or only if nobody was home. Return date for away mode. A shutter opened in the morning is closed once more if the sun heats the room too much.
- **Heat wave forecast**: limit lowered by 1 °C.
- Clearer messages: they now say whether they mean the windows or the shutters.
- Notifications: each type is “On” or “Limited”. The “+” adds a second time range for urgent ones.

## 0.3.0 (beta)

- **A sidebar page**, optional: window opening times first, then settings.
- **A single temperature limit** for the whole house.
- Notifications about the windows also arrive in Home Assistant, and are cleared everywhere once their time has passed.
- **Notifications**: a forecast in the evening, then a notification when it is time to open the windows and when it is time to close them, standard or urgent. You choose the hours when they are off.
- **Warm Spell** already includes heat protection: the wizard warns you if it is installed.
- **Prepare for heat waves**: the advice looks 7 days ahead. You open the windows on the nights before the heat, if the house can hold that coolness. Can be turned off.
- If the outdoor thermometer stops responding, the weather service replaces it, on the page too.
- Each room is automatically placed in the right Home Assistant area: the one chosen in Warm Spell, otherwise the one with the same name, otherwise the thermometer's.

## 0.2.0 (beta)

- The integration is now called **Cool Spell** (“À la fraîche” in French; before: “Protection thermique”). If you had 0.1.0, delete it and run the wizard again.

## 0.1.0 (beta)

First version: per-room forecast, closing the shutters before the sun arrives, learning, ventilation advice, closing the shutters on cold nights. Simulation at first.

Beta version: it has not yet been through a full summer in live control.
