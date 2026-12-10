# Panel: Register Graphs

The **Register Graphs** panel plots the control system's variables over time - one strip chart per register. Where the Register Table shows the latest value, this shows the history: the trend, the wobble, the moment something changed.

## What gives it data

The same decoded ModBus readings as the Register Table, drawn from sniffed and intercepted traffic. Each register you have chosen to show gets its own chart, and each chart plots the *Received* and *Sent* histories for that register.

## How to read it

- Each **chart** is one register, titled with its nickname and units (from the register settings).
- The lines scroll right to left as new readings arrive - the newest value is at the right edge.
- Where a register has both a *Received* and a *Sent* history, both are plotted, so tampering by the **NFQ Hook** shows as the two lines diverging - the device's real reading pulling away from the value you forwarded.
- Only registers marked **shown** appear; the panel adds and removes charts live as you change that.

## How to use the buttons

- **Configure Registers** - the same register editor as the Register Table: which registers show, their nicknames, factors, and units. Charts follow it live.
- **Register Presets** - load a scenario's register set-up (HVAC, Submarine, …) in one click.
- **Fit Data / Align Time** - how the charts scale. *Fit Data* scales each chart to the data it is showing; *Align Time* holds a shared time axis across all the charts in the panel so they line up moment-for-moment.
- The **−** (minimize) button collapses the panel.

There are no modals unique to this panel beyond the shared register editor.

## How it works

For each register it builds a strip chart bound to that register's history in the ModBus buffer, and animates it. The charts share one time reference, so **Align Time** can lock them to the same axis. A visibility check each frame shows or hides charts to match the registers' *show* setting, so toggling a register in Configure Registers adds or removes its chart without a reload.

## Why it's in the app

A single number tells you where a variable is; a line tells you where it is *going*. Many attacks and faults only make sense over time - a reading that drifts, a value that flatlines when a device is knocked out, a setpoint being nudged. Plotting each register as it streams in is how you see those as shapes rather than having to watch a number and remember.

## Why its output is what it is

One chart per register, with Received and Sent on the same axes, so a rewrite is unmistakable: the lesson is the *divergence*, and divergence is something you see, not compute. The shared-time option exists because comparing two variables (did the heater kick on when the temperature crossed the line?) only works if their clocks agree - so the panel makes lining them up one button.
