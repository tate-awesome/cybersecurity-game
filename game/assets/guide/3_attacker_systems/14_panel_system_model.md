# Panel: System Model

The **System Model** draws the physical process itself - the heated house, the submarine on its map - from the control traffic. It is the payoff of all the recon: the registers stop being numbers and become a thing you can watch move.

## What gives it data

On its **Sniffed** models, the ModBus values decoded from the traffic you intercepted (the same buffer the Register Table and Graphs read). The panel can also hold **Polled** models, which read the AP's poll instead - those belong to the defender, and holding a sniffed and a polled model side by side is the sharpest way to see tampering.

The sniffed models are:

- **Sniffed HVAC House** - the room, thermostat, window, vent, and heater.
- **Sniffed HVAC Chart** - the HVAC as a chart: the house's own temperature reading, the temperature the controller was told (what your vantage point forwarded on), and the heater state the controller commanded.
- **Sniffed Submarine Map** - the boat and its path on the grid.

## How to read it

- The drawing animates as readings arrive - the heater glows when it is on, the temperature reading moves, the boat travels its path.
- On the **Sniffed HVAC Chart**, the dashed line is labelled **"Controller Sees"**: the temperature your man-in-the-middle position forwarded to the controller. Next to the house's own reading, any gap between them is tampering in transit.
- With a **Sniffed** model and the matching **Polled** model both on screen, the two should agree when nothing is wrong - and disagree exactly when you are rewriting values.

## How to use the buttons

- **Dropdown** (when the panel offers more than one model) - switches which model is drawn. A panel with a single model has no dropdown; it is just titled after that model.
- **Auto-Switch** checkbox (only when the panel offers both polled models) - follows the AP's reported mode and swaps the model to match it automatically. Picking from the dropdown, or unchecking the box, turns it back off so your pick sticks.
- **Model View Style** (in the window bar) - choose which parts of the model are drawn and their colors.
- The **−** (minimize) button collapses the panel.

## How it works

Only one model is built at a time; switching tears down the current drawing and builds the new one in its place. Each model binds to its data source - a sniffed model to the intercepted-traffic buffer, a polled model to the AP poll - and animates from it. A single panel can be configured to offer one model or several; each copy of the panel remembers its own choice and Auto-Switch setting.

## Why it's in the app

Numbers do not make the stakes of a cyber-physical attack obvious; a house that overheats or a boat that steers off course does. The model is where an attack stops being abstract - you see the physical consequence of the register you rewrote. And putting the sniffed model beside the polled one is the course's central picture: what you made the controller believe, next to what is really true.

## Why its output is what it is

The sniffed HVAC chart's dashed line is the *forwarded* temperature rather than a setpoint, because sniffed traffic carries no setpoint - what a man-in-the-middle can actually show is the value it passed on, and that is the value that matters for tampering. The deliberate pairing of "Sniffed" and "Polled" models, and the Auto-Switch that keeps a polled view tracking the AP, are all built around the same comparison: the attacker's intercepted picture versus the defender's authoritative one.
