# Action: WiFi Switch

Moves your machine between your normal network ("home") and the lab device's own access point (the "device"). You run every other attack while connected to the device, so this is usually the first card you touch and the last you undo.

## How to use it

1. In **Home Network**, put the name of the network you normally sit on.
2. In **Device Name**, put the name of the lab device's access point.
3. The dot beside whichever network you are on is green. Press the button to switch to the other one: it reads **→ Device** when you are home, **→ Home** when you are on the device.

Unlike the other cards this is a switch, not an on/off process, so there is no "running" state - just which side you are on, shown by the green dot.

## What to put in the fields

- **Home Network** - the SSID you want to return to. The app guesses this from whatever network you launched on, so it is often already filled; correct it if the guess is wrong.
- **Device Name** - the SSID the lab hardware broadcasts (for example, an `AP-...` name). This is saved in your preferences, so it is remembered across workspaces - there is only one WiFi radio, whichever page switches it.

The two names cannot be the same: if you type a Device Name that matches Home (or vice versa), the card clears the clash and tells you why in the WiFi status.

## How to troubleshoot

- **Button says ⚠ Input.** One of the two names is blank. You need both - without the home name there would be no way back - so fill both before it will switch.
- **It won't go to the device.** Check the Device Name exactly matches the AP's broadcast name, and that you are in range.
- **Stuck switching.** The button locks briefly while the radio changes networks; give it a moment. If it never lands, the network name is probably wrong.
- **Entry is greyed out.** Once both names are saved, the field for the network you are *currently* on is read-only - that is a fact, not a choice. Switch away to edit it.

## Where to read the output

The green dot on the card itself tells you which network you are on. The window **footer** also shows your current network and remembers your home/device roles. Status messages ("Switching networks…", or which name is missing) go to the WiFi status log.

## How it works

The card drives your real WiFi radio. "On" means "on the device", so the button always points at where a press would take you. On the lab-exit cleanup (**Stop All Actions**), WiFi is switched back *last*, after every other action has torn down - because tearing those down (ARP Spoof restoring tables, and so on) needs working networking to finish first.

## Why it's in the app

The lab device runs its own access point, off your normal network. You have to join that AP to touch its traffic, and rejoin home afterwards. Folding that into a card - with the home name kept so you can always get back - means switching networks is one button, not a trip through the operating system's WiFi menu (which may be blocked anyway while the app runs as administrator).

## Why its output is what it is

The dot sits next to each entry rather than on the title because the state here is not "running / not running" but "which of two networks" - and a dot per network shows that directly. The relentless insistence on having *both* names before it will move is on purpose: a switch to the device with no home saved would strand you on the AP.
