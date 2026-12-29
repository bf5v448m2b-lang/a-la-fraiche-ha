# User guide

Cool Spell closes your shutters before the sun overheats the house. It also tells you when to open the windows to cool it down.

![The five steps: install, follow the wizard, describe the rooms, watch, turn on live control](../images/en/parcours.svg)

## 1. Before you start

- **Test your shutters.** Open and close each one from Home Assistant. Its state should change on screen.
- **Get a tape measure and your phone's compass.** You will use them to describe the windows.
- **Leave out anything the wind can damage**: awnings and exterior venetian blinds.

Does Warm Spell already heat your house? Do not install Cool Spell: Warm Spell contains the same protection. The wizard reminds you and tells you where to find it.

## 2. The setup wizard: the house

| Question | What to answer |
|---|---|
| Weather | A weather service that provides **hourly** forecasts. The wizard checks it |
| Temperature limit | The same for the whole house: 25 °C by default |
| Outdoor thermometer | Optional. In the shade, otherwise it reads too hot. If it stops responding, the weather service replaces it |
| Cloud cover sensor | Optional. Without it, the weather service is enough |
| Air conditioners | Offered if you have any. For 12 hours after they run, you get no advice to open the windows |
| Add a page to the sidebar | Leave checked: it shows the whole house on one screen |

## 3. The setup wizard: notifications

![A summer night: the forecast at 21:00, the message to open at 22:15, the one to close at 7:00](../images/en/soiree.svg)

Messages are only sent when opening the windows is worthwhile.

- **Evening forecast**: it tells you in advance when to open the windows and when to close them. You choose when to receive it, between 17:00 and 23:00. If the windows need to open earlier, it is sent 30 minutes before that.
- **Notification to open the windows**: it is sent once it is actually cooler outside.
- **Notification to close the windows**: it is sent 30 minutes before the time to close them. It disappears after 2 hours.

You can set each of the last two to off, standard or urgent. An **urgent** notification shows even in Focus mode.

![By time: standard notifications are off at night, urgent ones then arrive as standard](../images/en/heures-notifications.svg)

On the Settings page, each type has its own switch:

- **On** (orange bell): you receive notifications at any hour.
- **Limited** (blue bell with a Z): they are off during the hours shown below.

By default, both types are set to Limited, from 23:00 to 7:00. For urgent notifications, there are two more settings:

- The “+” button adds a second time range, for example while you work.
- **Replace them with standard ones**: on by default. During those hours, you still get a standard notification. If you turn this off, you receive nothing.

## 4. Describing the rooms

Go to **Settings, Devices & services, Cool Spell**. Choose **Add a room**, once for each room.

| Question | What to answer |
|---|---|
| Room name | The one you use: “Living room”, “Bedroom” |
| Thermometer | In the shade, away from windows, radiators and appliances that give off heat |
| Home Assistant area | Leave empty: the area with the same name is used, otherwise the thermometer's area |
| Floor area | In m² |
| Thermal mass | See below |

### Choosing the thermal mass

Thermal mass describes how long the room holds heat or coolness. Look at the surfaces the room's air touches.

| Choice | Your room |
|---|---|
| Lightweight | Timber frame, converted attic, plasterboard (drywall) everywhere, wood floor on joists |
| Medium | Walls insulated on the inside, tiled floor |
| Heavy | Stone, brick or concrete walls with no insulation on the room side, thick floor slab |

Not sure? Choose “medium”.

## 5. Describing each window

![Measure the panes without the frame, then read the orientation on a compass, facing the glass](../images/en/mesurer-fenetre.svg)

### Measuring the glass

Measure the glass only, without the frame: width × height, in meters. Add up the panes of one window. A pane of 50 cm by 120 cm makes 0.5 × 1.2 = 0.6 m².

If you only have the dimensions of the window with its frame, multiply its area by 0.7.

### Finding the orientation

In the room, stand facing the window and look straight ahead, outside. The direction the compass gives is the orientation of the window. Keep the phone away from metal and from the shutter, which throw off the reading.

Without a compass, open a map of your street with north at the top. A window that faces the bottom of the map faces south.

Choose one of the 8 directions, or enter degrees: north 0, east 90, south 180, west 270.

### In a wall or in the roof

Choose “In the roof” for a sloping window. In summer, it gets much more sun than a window in a wall.

### Obstacle (optional)

- **House or trees opposite**: fill in “Sun hidden below”.
- **Balcony or roof overhang**: fill in “Sun hidden above”.

The obstacle is given in degrees above the horizon. A house opposite whose roof rises 4 m above the middle of your window, at a distance of 10 m, hides the sun below about 22°. Leave empty if you are not sure.

### Control this shutter

Uncheck this box for a shutter that the integration must never move. It still takes into account the sun that comes in through that window.

One shutter can cover several windows of a room. Choose that shutter for each of them: they will share a single decision.

## 6. Watching for a few days

At first, **Live control** is off: no shutters move. Open **Cool Spell** in the sidebar.

![The Settings page: the status and last decision, the main settings, then each room](../images/en/page-reglages.svg)

On a sunny day, check two things:

- **The shutter would close a little before the sun reaches the glass.** If not, correct the orientation.
- **The forecast maximum is close to the real one**, with shutters open. It improves with measurements.

## 7. Turning on live control

1. Turn off any automations that already close these shutters because of the sun.
2. Turn on **Live control**, on a day when you are at home.

You can still move a shutter yourself. It is then left alone for 2 hours or more.

## 8. Morning, evening and away (optional)

These features are on the Settings page, off by default. They act on the controlled shutters, sorted into groups, and only in simulation as long as **Live control** is off.

| Switch | What it does |
|---|---|
| **Open shutters in the morning** | Opens the shutters at the chosen time, never before sunrise |
| **Close again if too sunny** | A shutter you opened by hand in the morning is closed once more, after 20 minutes, if the sun heats the room too much. If you reopen it, it stays open |
| **Close shutters in the evening** | Closes once per evening. You set how long **before** or **after** sunset |
| **Only if nobody was home today** | In the evening, closes only if, since 4:00 in the morning, no shutter has been moved by hand and no tracked person was home |
| **I'm away** | Keeps the shutters of the away group closed until you return. **End on a date**: away mode switches off by itself on the chosen day and time |

- If you have already moved a shutter that morning, it is not opened automatically. A shutter that would have to close again right away because of the sun opens once the sun has moved past.
- **Patio doors and French doors:** if a shutter must stay open when you go out, uncheck **Control this shutter**. It will never be closed.
- A closed shutter lets less air through: keep this in mind on evenings when you open the windows.

| Group | Its shutters |
|---|---|
| **Living area** | Open in the morning at the time set for the living area, close in the evening |
| **Bedrooms** | Open at their own time, close in the evening |
| **Away group** | Close and stay closed while you are away. The other shutters carry on as usual |

By default, the shutters of rooms named “bedroom” are in **Bedrooms**, the others in **Living area**, and all of them in the away group. To change the groups or choose the people to track: **Configure**, **Shutter groups and away mode**. If you choose people, you count as away when none of them has been home for 30 minutes.

If Warm Spell already controls your shutters, leave these switches off.

## Day to day

![The Ventilation page: when to open the windows next, then the details for each room](../images/en/page-aeration.svg)

Open the windows when you can. If you do not, the shutters protect the house just the same.

### Too dark or too hot

- **A shutter closes too often?** Raise the temperature limit by one degree, or choose **Daylight**.
- **The house stays too hot?** Lower the temperature limit, or choose **Coolness**.

### All the settings

| Setting | Effect |
|---|---|
| **Sun protection** | Closes and reopens the shutters according to the sun budget |
| **Priority** | **Daylight**: closes less, and tolerates 1 °C above your limit. **Balanced**: the default. **Coolness**: aims for 1 °C below your limit |
| **Ventilation advice** | Turns all notifications about opening and closing the windows off or back on |
| **Prepare for heat waves** | Looks 7 days ahead instead of 48 hours, so that you open the windows on the nights before the heat |
| **Evening forecast time** | 21:00 by default |
| **Close shutters on cold nights** | Closes in the evening to keep the heat in, and reopens in the morning. Off by default |
| **Earliest shutter opening** | The time before which no shutter is opened in the morning |
| **Earliest bedroom shutter opening** | The same, for bedrooms. 9:00 by default |

## If something goes wrong

- **A shutter does not move.** Read the reason shown next to the room, then check that **Live control** is on. After you move a shutter yourself, it is left alone for 2 hours or more.
- **A repair reports a shutter.** It did not reach the requested state after two attempts. Operate it from Home Assistant to check the motor and the wireless connection.
- **A repair reports the weather.** Forecasts have been missing for 3 hours. Check the weather service. No more shutters are closed without forecasts.
- **Nothing closes although it is mild outside and hot inside.** See [In cold weather](HOW_IT_WORKS.md#in-cold-weather).
