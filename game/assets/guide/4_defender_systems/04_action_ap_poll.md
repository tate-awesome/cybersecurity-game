# Action: AP Poll

Connects the app to the Access Point and keeps asking it for data. Every defender panel reads from this connection, and every defender control sends its commands through it, so this is the first card to start.

## How to use it

1. Join the AP's network first (see **Connecting to the Access Point**).
2. Check the address in the card's field. The usual one is already filled in.
3. Press **Start**. The dot goes yellow and the card reads **Waiting for response...** until the AP answers, then the dot turns green and it reads **Connected**.
4. Press **Stop** to disconnect. The readings you already have stay on screen, but they stop updating.

## What to put in the fields

- **AP URL** - the address of the AP. On the lab network this is `http://192.168.4.1`. Change it only if your instructor gives you a different one.

The field locks while the card is running. Stop it to edit the address.

## How to troubleshoot

- **It stays yellow, then stops.** The AP never answered. The card gives up after about 10 seconds. Check that you are on the AP's network and that the address is right.
- **It was connected and is now waiting.** The connection dropped. The card keeps trying and reconnects by itself once the AP answers again.
- **The panels are empty.** Check that this card is green before you look anywhere else.
- **A control looks on, but nothing changed.** If AP Poll is not running, a command waits in line until it is. The other card can already show green while its command is still waiting. Start AP Poll and the command is sent.

## Where to read the output

- **The card itself** - whether the AP is answering.
- **Packet Log**, **Variable Graphs**, and the **Polled** models - the readings.
- **Flags** and **Filters** - the error-detection flags and the current settings.
- **Notifications** - an error if the connection is lost or never made, with a link to the fix.

## How it works

Every two seconds the card sends the AP an HTTP request, and the AP replies with its current data: what the client reported, what the server reported, the settings, and the flags. The app unpacks that one reply and hands each piece to the panel that shows it.

Commands use the same connection. When you press a button or move a slider, the app puts the command in line, and it goes out right away instead of waiting for the next poll. The control then shows what the AP confirmed. If the AP cannot be reached, the control goes back to its old state and an error appears in your notifications.

The app remembers whether this card was running. If it was on when you left a workspace, it connects again by itself when you return.

## Why it's in the app

A defender has something an attacker does not: permission to ask. Polling is how real operators watch equipment, with a question on a schedule and a direct answer from the device. Keeping it on one card means every panel shows the same moment, and there is only one connection to check when something looks wrong.

## Why its output is what it is

The card separates *running* from *connected* because they are different facts. Running means the app is asking; connected means the AP is answering. A panel full of old readings looks healthy, so the card tells you plainly when the answers have stopped.
