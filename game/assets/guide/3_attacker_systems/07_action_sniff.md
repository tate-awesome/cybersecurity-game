# Action: Traffic Sniff

Turns on packet capture. Everything your network card sees from now on is copied into the app, where the rest of the attacker panels read it. This is the source almost every sniffed panel draws from.

## How to use it

1. Connect to the network you want to watch (see **WiFi Switch**).
2. Press **Start Sniffing**. The dot turns green and packets begin filling the **Packets** panel.
3. Press **Stop Sniffing** to stop capturing. What you already caught stays in the capture until you clear it.

There are no fields - it captures everything the card sees, and you narrow it down afterward with the Packets panel's filter.

## What to put in the fields

Nothing. Sniff is deliberately all-or-nothing: it grabs every packet, and you decide what matters later by filtering. That keeps the capture complete rather than making you guess in advance what to keep.

## How to troubleshoot

- **No packets appear.** You may not be seeing any traffic to capture. On a quiet network the only traffic that reaches your card is broadcast chatter and your own - to see the control conversation you also need to be in its path (see **ARP Spoof**).
- **"Failed to start sniffer."** The card could not open the network interface - often a permissions problem. The app generally needs to run as administrator to capture.
- **Too much noise.** That is expected - open the Packets panel's **Filters** and hide broadcast traffic, or show only ModBus.

## Where to read the output

Everything sniffed flows into the sniffed panels:

- **Packets** - the raw stream, filterable.
- **Activity** - how fast packets are arriving.
- **Hosts** - who is talking to whom.
- **Register Table / Register Graphs / the Sniffed System Model** - the ModBus values decoded out of the captured traffic.

Captured packets carry the *Traffic Sniff* observer, so you can tell them apart from packets pulled in by ARP Spoof, the NFQ Hook, or a loaded capture file.

## How it works

Starting the card puts the network card into promiscuous capture and hands every packet it sees to the app's buffer, which the panels read from. It stores nothing to disk by itself - the live capture lives in memory, and the capture-file buttons in the window bar are what save or load it. Capturing keeps running across a page refresh, so you do not lose your stream by moving around the app.

## Why it's in the app

Sniffing is the foundation of passive reconnaissance and the feedstock for everything downstream. Rather than build a dozen narrow captures, the app captures everything once and lets each panel and filter view the same stream its own way - so "start sniffing" is a single, obvious first step, and the richness comes from how you read it.

## Why its output is what it is

It captures *all* traffic on purpose: a control network is mostly background noise with the signal buried in it, and you usually do not know in advance which packets matter. Grabbing everything and filtering afterward means you never miss the one exchange you needed - the opposite trade-off from the defender's clean, pre-digested poll. The *Observer* tag on each packet is what lets you keep straight which tool put it there once several are running at once.
