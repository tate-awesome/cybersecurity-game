# Panel: Variable Graphs

The **Variable Graphs** panel plots each of the system's variables over time, one strip chart per variable. It is the defender's version of the attacker's **Register Graphs**, drawn from the AP's reports instead of captured traffic.

## What gives it data

The **AP Poll**. Each chart draws a line for every source that reports that variable, so one chart can hold several versions of the same value.

## How to read it

The charts follow whichever system the AP is running:

- **HVAC** - Temperature and Heater. The heater is drawn as 1 for on and 0 for off.
- **Submarine** - X Position, Y Position, Bearing, Speed, and Rudder Angle.

The lines scroll from right to left, with the newest value at the right edge. Their names tell you the source:

- **Client** - for the submarine, its real position and the commands it acted on. For the HVAC, the room temperature as the server has it, after any filtering.
- **Client (Noisy)** - the submarine's sensor reading, which is what it sends to the server. Only position and bearing have one.
- **Server** - the value as the controller has it: the position it believes, after any filtering, and the commands it sent. Submarine only.
- **Target** - the goal: the temperature set point, or the submarine's target X and Y.

A few patterns to learn:

- **Client and Server together** - the two ends agree. This is normal.
- **Client and Server apart** - a value changed between them. Look at which variable it is: position and bearing travel to the server, speed and rudder travel to the client.
- **Client (Noisy) jittering around Client** - ordinary sensor noise. A wider jitter means more of it. If **Server** stays closer to **Client** than the noisy line does, the filter is doing its job.
- **Client closing in on Target** - the control loop is working.

## How to use the buttons

- Drag a chart sideways to look back in time. Hold **Shift** and scroll to zoom. Right-click to return to the live view.
- The **−** (minimize) button collapses the panel to its title bar.

There are no modals on this panel. Some workspaces have a **StripChart Style** button in the window bar, which changes the colors.

## How to troubleshoot

- **The charts are empty.** Check that **AP Poll** is connected.
- **A chart is not moving.** You may have dragged it back in time. Right-click it to return to the live view.
- **You expected a Server line and there isn't one.** For the HVAC, only the server reports, so there is just one line for each value.

## How it works

Readings arrive about every two seconds. Between them, each line stays flat and then steps to the new value, because the app does not know what happened in between and does not guess. When the AP changes systems, the panel swaps to that system's charts.

## Why it's in the app

Encryption is meant to change what an attacker sees without changing how the system runs, and you need both halves to prove it. In the encryption lessons this panel sits beside a **Sniffed** model: the graphs show that the system is carrying on normally while the attacker's picture falls apart.

## Why its output is what it is

All the sources for a variable share one chart because comparing them is the whole job. A single line can look perfectly reasonable and still be false. Two reports of the same value that disagree cannot both be right, and that is something you can see at a glance.
