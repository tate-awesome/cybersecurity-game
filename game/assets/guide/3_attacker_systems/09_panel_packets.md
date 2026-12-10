# Panel: Packets

The **Packets** panel is the raw capture, one row per packet, newest at the bottom. It is where sniffed traffic lands and where you do the detective work of picking the signal out of the noise.

## What gives it data

Every packet captured by **Traffic Sniff**, pulled in by **ARP Spoof** or the **NFQ Hook**, or loaded from a capture file. Each row's *Observer* column names which of those put it there.

## How to read it

Each row is a packet; the columns are its fields. Which columns show, and in what order, is up to you (see **Columns** below), but the ones you will lean on most are:

- **No.** - the packet's number, in capture order.
- **Time** - when it was caught.
- **Source / Destination Host** - who it is between. These read the device's **nickname** (from Configure Hosts, or set for you by an NMap scan) when it has one, and fall back to its address otherwise.
- **Protocol** - what it carries (ModBus, ARP, TCP, …).
- **ModBus Info** - for ModBus packets, what they are doing (read/write, request/response, which registers and values).
- **Observer** - which tool caught it.
- **Direction** - whether this machine sent it, received it, or only saw it pass by.

Click a row to select it. The **Activity** panel, when paused, shows the full decoded dump of whatever you select here.

## How to use the buttons

- **Filters** - opens the filter overlay (see below). This is the main tool for making sense of the stream.
- **Columns** - choose which columns are shown and drag them into the order you want.
- **Pause / Resume** - freezes the console at the current packet so you can study it without rows scrolling past; new packets keep being captured in the background and appear when you resume. Pausing also freezes the **Activity** and **Hosts** panels, which switch to showing the selected packet.
- **Clear All Captured Data** - empties the whole capture (packets, graph, ModBus readings, statuses), starting over on nothing.

## How to use the Filters overlay

The overlay is a set of boxes grouped into **Hosts**, **Type**, **ModBus**, and **Meta** sections. Point at any section, field, or box to read what it matches.

- **Click a box once** to show *only* those packets; **click again** to *hide* them; **click a third time** to stop filtering on it.
- Boxes in the same field are "any of these"; different fields must *all* match.
- Type a **host** (part of an IP, MAC, or nickname) or pick a **register** to filter on specific devices or variables. The **Pairs** field matches traffic between two particular hosts in either direction.
- The filter under the boxes is the same thing written as text - copy it, paste one in, or type your own. A filter that cannot be read is ignored and the last working one is kept.

Common first moves: hide **Broadcast** to kill the background chatter, or show only **Is ModBus** to see just the control traffic.

## How it works

The panel reads forward from the live capture every frame, adding the new packets that pass your filter. Paused, it reads no further than the packet that was newest when you paused, but still re-applies the filter if you change it - so you can re-slice a frozen moment without it moving. The host columns resolve nicknames at display time, so renaming a device (or running a scan) relabels the rows at once.

## Why it's in the app

This is the ground truth of what crossed the wire - the evidence behind every other sniffed panel. The charts and models are interpretations; the Packets panel is the thing itself. When a reading looks wrong, this is where you come to see exactly which packet said so.

## Why its output is what it is

It shows raw packets, in capture order, because that is what sniffing actually gives you - unlike the defender's tidy poll. The heavy investment in filtering and columns is the answer to that rawness: the capture is complete and noisy on purpose, so the panel's job is to let you carve the view down to the few packets that matter without ever throwing the rest away.
