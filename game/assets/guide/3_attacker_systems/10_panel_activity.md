# Panel: Activity

The **Activity** panel has two faces. Live, it is a **packets-per-second** strip chart - the pulse of the network. Paused, it turns into a full dump of the one packet you selected in the Packets panel.

## What gives it data

The same capture the Packets panel reads. Live, it counts how many packets arrive each second; paused, it shows the complete decoded contents of the selected packet.

## How to read it

- **Live (the strip chart).** The line is packets per second, scrolling right to left. A flat, low line is a quiet network; a spike is a burst of traffic - a scan, a flood, or a device waking up. It is a sense of *volume and rhythm*, not of content.
- **Paused (the packet dump).** Every layer of the selected packet, fully expanded, in monospace - the same depth of detail a protocol analyser would show. This is where you go when a single packet needs reading byte by byte.

## How to use the buttons

- **Pause / Resume** - the same control as on the Packets panel; they pause together. Pausing swaps the chart for the selected-packet dump; resuming swaps back.
- **Fit Data / Align Time** - how the strip chart scales: fit the visible data to the panel, or hold a shared time axis so it lines up with other strip charts.
- The **−** (minimize) button collapses the panel to its title bar.

There are no modals on this panel.

## How it works

The panel watches the capture's pause state. Live, it polls the packets-per-second window each frame and draws it as a strip chart. When you pause, it hides the chart and shows a read-only text area in the same spot, filled with the full dump of whichever packet is selected; select a different packet while paused and the dump updates. Resume, and the chart comes back.

## Why it's in the app

Two different questions share one panel because you rarely need both at once. Live, you want to know *how much* is happening - is the network busy, did my DoS land, is something flooding. Stopped, you want to know *exactly* what one packet says. Putting the rate chart and the deep dump in the same place, keyed to the pause you already use, means one panel answers both without cluttering the layout.

## Why its output is what it is

A rate chart, not a packet list, when live: the Packets panel already lists packets, so the complement is the thing it *cannot* show at a glance - the shape of traffic over time. And a full, raw dump when paused rather than a summary, because by the time you have frozen the stream and picked one packet, you want everything in it, not a tidied view.
