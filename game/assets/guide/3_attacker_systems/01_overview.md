# Overview

This chapter covers the attacker side of the lab: the **Actions** you run and the panels that show you what they turn up. Everything here is meant for the lab network you were given. These tools act on real traffic, so point them at nothing else.

## The attacker's role

You play a machine that has gotten onto the control network and sits in the middle of it. A control system is a loop: sensors report a reading, a controller decides what to do, and an actuator carries it out, over and over. Your job is to get between the devices in that loop - to watch the ModBus traffic that runs the physical process, work out what each value means, and, once you understand it, change values in transit to make the process misbehave.

So the work comes in two halves, and the chapter follows them:

- **Reconnaissance.** Find the devices, capture their traffic, and read it until you know which register is the temperature, which is the heater, which way the boat is steering.
- **Interference.** Put yourself in the path of that traffic (ARP Spoof), then alter it (the NFQ Hook and the Modifiers), or simply knock a device off the network (DoS).

## How the attacker gets information: sniffing

You do not get to ask the control system anything. You take what crosses the wire. Turning on **Traffic Sniff** puts your network card into a mode where every packet it sees is copied into the app's capture - yours, the devices', the background chatter, all of it. **ARP Spoof** and the **NFQ Hook** feed the same capture with the packets they pull through your machine, and each packet is tagged with which tool caught it (its *Observer*).

Sniffed data is **noisy sensor data intercepted from the live control cycle**. It is whatever happened to pass your card while you were watching: it can be incomplete, it arrives in whatever order the network delivered it, the same ModBus exchange can show up more than once as it is seen at different points, and if you are not actually in a packet's path you never see it at all. Reading it is detective work, which is why so much of this chapter is about filtering and labelling it until it makes sense.

## How the defender gets information: polling

The defender does not intercept anything. The defender's panels talk to the Access Point (the control device itself) over a plain request channel: **AP Poll** asks the AP's data endpoint every couple of seconds, and the AP answers with a clean, complete snapshot of its current state. That is *polling* - a question asked on a schedule, and an authoritative answer delivered in reply.

Polled data is **delivered by the AP through polling**: it is ground truth, in order, never duplicated, and never missing - but only the defender has that channel. You, the attacker, never get it. (The defender tools appear in the next chapter; they are mentioned here only so the contrast is clear.)

## Sniffed vs. polled, side by side

|                | Sniffed (attacker)                              | Polled (defender)                          |
|----------------|--------------------------------------------------|---------------------------------------------|
| Where it comes from | Packets intercepted off the wire                | The AP's answer to a direct request         |
| How it arrives | Whatever crosses your card, as it crosses it     | A full snapshot on a fixed schedule         |
| Completeness   | Partial - only what you can see from where you sit | Complete - the AP reports everything        |
| Noise          | Duplicates, out-of-order, background traffic     | One clean value per register                |
| Trust          | What you could *steal*; may be stale or tampered | The device's own report                     |

Holding the two next to each other is the point of the exercise. If you are altering values in transit, the defender's polled reading and your sniffed/forwarded reading drift apart - and that gap is exactly what a defender watches for.

## Which panels use which

**Sniffed - the attacker panels in this chapter:**

- **Packets** - every intercepted packet, filterable.
- **Activity** - packets-per-second, and a full dump of the selected packet.
- **Hosts** - the devices seen and the traffic between them.
- **Register Table** (Readings and Modifiers) and **Register Graphs** - ModBus register values decoded from sniffed traffic.
- **System Model**, on its *Sniffed* models (Sniffed HVAC House, Sniffed HVAC Chart, Sniffed Submarine Map) - the physical process drawn from what you intercepted.

**Polled - the defender panels (next chapter):**

- **System Model**, on its *Polled* models (Polled HVAC Chart, Polled Submarine Map), plus the defender's Filters, Flags, and graphs - all driven by the AP Poll.

A quick tell: a panel or model with **Sniffed** in its title is reading the wire; one with **Polled** is reading the AP.
