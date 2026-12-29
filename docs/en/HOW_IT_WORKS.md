# How decisions are made

## The sun budget

A room can take a certain amount of sun before it exceeds your limit. That is its budget. It is large in cool weather and zero during a heat wave.

![The sun budget: with shutters open the room exceeds the limit, with the chosen shutters closed it stays below](../images/en/budget-soleil.svg)

At each calculation, the integration:

1. forecasts the room's temperature over 48 hours, with shutters open;
2. lets the sun in if the limit holds;
3. otherwise, adds shutters to close one by one, starting with the one that keeps out the most heat per hour of shade;
4. stops as soon as the limit holds, or when closing more would make almost no difference.

The two-day horizon matters. The heat stored today will still be there tomorrow: the day before a heat wave, the integration closes the shutters earlier than that day alone would require.

## What goes into the forecast

- **The sun**: its position, calculated for your location, the window's orientation, its area, its tilt, and any obstacle.
- **Clouds**: the forecast percentage. If your weather service does not provide it, it is estimated from the forecast conditions.
- **The glass**: ordinary double glazing lets through about 60% of the sun. With the shutter closed, about 10% still gets through.
- **Outdoor air**: the forecasts, corrected by your outdoor thermometer for the first few hours.
- **The room**: its current temperature and what the integration has learned about it.

### Your windows: never assumed open

The forecast assumes closed windows. Nobody opens the windows every night, all night, in every room: the protection never counts on it.

If you have opened the windows, the thermometers show it. The calculation takes this into account after 5 minutes, room by room, and may let the sun in for longer. If the room then warms up, the shutter closes.

## In cold weather

If the forecast outdoor temperature is below 12 °C on average over 48 hours, no shutters close because of the sun. Every ray saves heating.

This rule has no exceptions. A room with a lot of glass may therefore exceed its limit on a cold, sunny day. Open a window for a few minutes or close the shutter yourself: your action is respected.

## When a heat wave is forecast

The protection aims for 1 °C lower if, within three days, the weather forecast shows one day at 30 °C, or two days at 25 °C followed by nights at 16 °C or more. With the **Coolness** priority, this is already the case: nothing changes.

## When a shutter moves

The integration recalculates every 5 minutes and each time a shutter moves.

| Situation | Decision |
|---|---|
| The plan calls for closing | Closes 30 minutes before the sun arrives |
| The sun has left the window | Reopens |
| Closing is no longer needed while the sun is still there | Reopens once the calculation has said so for 60 minutes, if at least 60 minutes of sun remain |
| The sun has set | No reopening before morning, at the **Earliest shutter opening** time |
| You touch a shutter | It is left alone for 2 hours |
| You reopen a shutter that was protecting the room | It stays open until the sun has moved past |

If **Open shutters in the morning** is off, the integration only reopens the shutters it closed itself. If you or another system close one again, it stays closed.

To spare the motors, a shutter waits 20 minutes between two movements and moves at most 6 times a day on the integration's orders.

## When information is missing

| What is missing | What the integration does |
|---|---|
| A room's thermometer, silent or stuck on the same value for 6 hours | It uses the last measurement if it is less than 24 hours old, otherwise the average of the other rooms, otherwise an estimate based on the weather. The displayed reason says which |
| The forecasts | The last ones received are used for 6 hours. After that, no more shutters are closed. A repair appears after 3 hours |
| A shutter that is unavailable or moving | It waits |
| A shutter that does not respond within 3 minutes | One more attempt only, then a repair |

## What the integration learns

At first, it estimates each room from its area and its thermal mass. Then, every three hours, it compares the measured temperature with its forecast. It corrects three values:

- how fast the room follows the outdoor temperature;
- the warming caused by the sun coming in;
- the heat given off by occupants and appliances.

It needs a few weeks of mild or hot weather. The oldest measurements count less and less.

If you change a window, the room's area or its thermal mass, learning for that room starts again from zero.

## What it does not learn

- **Nothing when heating may be running.** If the 24-hour outdoor average is below 14 °C, the measurements are discarded.
- **Open windows.** Measurements taken while opening the windows is advised are discarded, as is any variation too far from the forecast. A window opened only slightly may go unnoticed.
- **Your habits.** It guesses neither your schedule nor your preferences. The limit and the priority remain your choices.
- **Your measurements.** A wrong area or orientation is not corrected. To check the orientation, watch when the sun reaches the glass.
- **Air conditioning.** Add your air conditioners in **Configure**: measurements taken while they run are discarded.

## Opening the windows at the right time

Closing the shutters keeps the heat outside. To get rid of the heat that has already come in, you need to open the windows when the outdoor air is cooler.

The integration advises opening the windows when two conditions are met: the room is hot or about to be, and it is at least 2 °C cooler outside. It advises closing them when the outdoor air becomes almost as warm as the room.

### At night

The integration calculates one time range for the whole house. It starts when the outdoor air can cool a first room and ends when that air would warm it.

1. **The forecast, in the evening at 21:00** (adjustable from 17:00 to 23:00), tells you when to open the windows and when to close them, even in the middle of the night. It also tells you how much you gain by opening them at bedtime instead, and how much you lose by closing them at 7:00. If the night stays too hot, it advises keeping them closed.
2. **The notification to open the windows** is sent after a check: two readings 10 minutes apart must show at least 2 °C less outside. Without an outdoor thermometer, the weather service serves as the measurement and 3 °C is needed.
3. **The notification to close the windows** is sent 30 minutes before the end, or earlier if the air warms up faster than forecast.

You choose the hours when these notifications are off. If the right moment is an hour late, a message says “Not yet”. If the windows need to open before the forecast is due, you are told 30 minutes in advance. If a time changes by at least 30 minutes within the hour after the forecast, you receive a single correction.

If a room's windows stay closed on four advised nights in a row, that room no longer sets the times and is no longer mentioned. It comes back as soon as its measurements show that its windows have been opened.

### Preparing for a heat wave

The advice looks at the 7-day forecast, if your weather service provides it. When a room is due to exceed your limit in several days, the integration calculates how much of tonight's coolness it will still have then. If at least 0.5 °C is left, it advises opening the windows tonight, and says why.

In a heavy house, you can open the windows several nights in advance. A lightweight house would have lost all that coolness by then: the page announces the heat and says it is too early.

With **Prepare for heat waves** off, the advice looks 48 hours ahead, like the shutters.

**Air conditioning.** You get no advice to open the windows while it is running, or for the next 12 hours. If you had already received opening times, a message tells you to keep the windows closed.

Forecast rain, thunderstorms and strong wind are flagged. Noise and the risk of intrusion are left to your judgment.

## Morning, evening and away

Optional features. Morning and evening apply to **Living area** and **Bedrooms**. Away mode takes priority over everything else. Next come your own actions, respected for 2 hours.

| Feature | Rule |
|---|---|
| Morning | Once a day, within 2 hours after the set time, once the sun is up. Not if you have moved that shutter since 4:00 |
| Evening | Once a day, within 2 hours after the closing time. A shutter closed for the evening is not reopened before the next day |
| Away | The shutters of the away group close. On your return, those it closed reopen, in daylight and after the set time |

A shutter moved by Home Assistant does not count as someone being home.

A person whose position is unknown counts as present.

## Closing shutters on cold nights

This feature is off by default. When the forecast average is below 12 °C, it closes the shutters 30 minutes after sunset to keep the heat in. It reopens them at sunrise, no earlier than the time you set. It only reopens what it closed.

## With Warm Spell

The two integrations tell each other about their commands. When one of them moves a shutter, the other never mistakes it for an action of yours.

When **Live control** is on here, Warm Spell no longer protects those shutters from the sun. Warm Spell manages morning, evening and away mode: do not turn those features on here.

## What is out of scope

- Awnings, exterior venetian blinds and anything else the wind can damage.
- Intermediate positions: a half-closed shutter can catch the wind.
- Everyday scenes: waking up, movie night, leaving on vacation on a set date.
- Control of air conditioning and fans.
