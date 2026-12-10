# The Actions Panel

Every attack you run lives in the **Actions** panel, as a card. The cards all work the same way, so this page covers what they share; the pages after it cover each action in turn.

## The cards

Each card is one action - Traffic Sniff, ARP Spoof, and so on. A card has:

- A **title** naming the action.
- A **status dot** on the left of the title: grey when the action is off, yellow while it is starting or stopping, green while it is running. (A few cards, like WiFi Switch, show their dots next to the entries instead, because they are a switch rather than a simple on/off.)
- Zero or more **entry fields** for the targets or names the action needs.
- A **Start / Stop button** across the bottom.

## How to use a card

1. Fill in any entry fields the card has (the page that covers that action says what goes in them).
2. Press **Start**. The dot goes yellow while the action sets itself up, then green once it is really running.
3. Press **Stop** (the same button, now relabelled) to end it.

While a card is running, its entries lock - the targets are fixed for that run. Stop it to edit them again.

## What the button tells you

- **⚠ Input** - an entry is still empty. Fill it before the card will start.
- **Start / Stop** - the normal states.
- **Cancel** - shown while *starting*. Some actions (ARP Spoof) spend a few seconds finding their targets before they are truly active; pressing Cancel during that window calls off the start.
- **Running** (greyed out) - shown by an action that finishes on its own and cannot be stopped partway, such as an NMap scan.

## The panel's buttons

- **Sort Cards** - opens an overlay where you drag the cards into the order you want. Useful when a lesson shows several actions at once.
- **Stop All Actions** - stops every running action at once, and returns the network to normal (for example, ARP Spoof restores the devices' ARP tables and the WiFi Switch reconnects to your home network). This is the safe way out of any exercise.
- The **−** (minimize) button collapses a card's entries to its title bar, to save room; the caret on the card's own title bar does the same for that one card.

## How it works

Each card is a thin front end for a background *process* - the thing that actually touches the network. Starting a card starts its process; the card then checks on that process every frame and keeps the dot, the button, and the lock in step with what the process is really doing. That is why the dot can sit on yellow for a moment: the card shows you the state the process has actually reached, not just the one you asked for. A running process keeps going even if you leave the page and come back - the card finds it again and picks the status back up.

## Why it's in the app

Real offensive work is a handful of tools run together - sniff while you spoof, spoof while you intercept. Collecting them as cards in one panel lets a lesson hand you exactly the actions it is about and no others, in a layout you already know how to read, and gives you one button (**Stop All Actions**) to put everything back when you are done.

## Why its output is what it is

The card deliberately shows *confirmed* state, not wishful state. An attack that looks on but is quietly broken is worse than useless, so the dot and button wait for the process to confirm. The honest yellow-then-green (and the plain **Running** on actions that cannot be interrupted) is there so you always know whether an attack is really live.
