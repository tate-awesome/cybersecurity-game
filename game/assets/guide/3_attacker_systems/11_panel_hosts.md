# Panel: Hosts

The **Hosts** panel is the network drawn as a picture: every device seen as a chip, and the traffic between them as arrows. It answers "who is on this network, and who is talking to whom?"

## What gives it data

The devices and traffic in the capture - so it fills in as **Traffic Sniff**, **ARP Spoof**, the **NFQ Hook**, or a loaded capture bring packets in. An **NMap** scan populates it quickly with named devices.

## How to read it

- Each **chip** is a device (a MAC address). Its label is the device's **nickname** (from Configure Hosts, or from a scan - for example **Local** and **Access Point**), or, with no nickname, the last three bytes of its MAC. Named devices are drawn bold with a heavier outline, so the ones you only know by MAC fade into the background.
- The **Access Point** is kept in the middle; other devices fill the cells around it.
- **Arrows** flash for recent traffic, live - so you can watch a conversation happen. A packet sent to everyone (broadcast) draws an arrow to every host.
- A small **IP tab** hangs off a chip showing the IP of the traffic it is carrying right now.

When the capture is **paused**, the arrows stop flashing and the panel instead traces the path of the single selected packet - its source, destination, and how it travelled.

## How to use the buttons

- **Configure Hosts** - opens the host editor (see below).
- **Clear Hosts** - forgets every device the graph has seen, so it starts over from the next packets. Nicknames you set are kept.
- **Ring View / Table View** - switches the layout. *Table* spreads the hosts evenly across a grid; *Ring* puts the AP in the centre with the rest around it (where busy chips are drawn on top). Pick whichever reads better for the number of devices on screen.
- The **−** (minimize) button collapses the panel.

## How to use the Configure Hosts modal

It lists every device (by MAC) the graph has seen. For each you can:

- Set a **nickname**, so it shows by name here and in the packet columns and filters.
- **Hide** it from the graph, to clear away devices you do not care about.

The graph follows the setting live, so a nickname or a hide takes effect as soon as you make it.

## How it works

The panel keeps a cell per device: new ones take the first free spot, and a hidden host leaves its cell empty. Nicknames are read at draw time, so editing one relabels the chip at once. Live, it flashes arrows for the traffic of the last moment; paused (shared with the Packets panel), it switches to drawing the exact path of the selected packet instead.

## Why it's in the app

Addresses in a table are hard to hold in your head; a map is not. Seeing the devices laid out, named, with traffic flashing between them, is how you spot the shape of the network - which device is the controller, which is the AP, who talks to whom - and pick the right pair before you run ARP Spoof.

## Why its output is what it is

Named, bold chips for known devices and faded MAC-only ones steer your attention toward the hosts you have identified. The live-arrows / paused-path split mirrors the rest of the sniffed panels: moving, it shows the network's activity; frozen, it shows one packet's journey - the same packet the Packets and Activity panels are focused on.
