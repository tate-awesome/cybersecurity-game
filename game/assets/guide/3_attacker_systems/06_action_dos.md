# Action: DoS Attack

Floods a target with traffic so it cannot keep up with its real work. Where ARP Spoof is quiet and surgical, this is the blunt instrument: take a device off the network and see what the physical process does without it.

## How to use it

1. Identify the device you want to overwhelm (see **NMap** and the **Hosts** panel).
2. Put its address in **Target IP 1**. If you want to hit two at once, add a second in **Target IP 2**.
3. Press **Start Attack**. The dot goes green while the flood runs.
4. Press **Stop Attack** to end it.

## What to put in the fields

- **Target IP 1** - the address of the device to flood. On the lab network this is typically the control device or the AP.
- **Target IP 2** - optional, a second target to flood at the same time.

Enter the IP of a real lab device. As with every action, aim it only at the lab network you were given.

## How to troubleshoot

- **Button won't start.** Target IP 1 must be filled.
- **Nothing seems to happen.** A device may absorb the flood for a while; watch the **Register Graphs** and the **Sniffed System Model** for the moment its readings stall or stop updating. Confirm the address is right and that the device is actually on the network.
- **Want it to stop affecting the network.** Stop the attack (or **Stop All Actions**).

## Where to read the output

The effect shows up as an *absence*, so watch the panels that track the device:

- **Register Table / Register Graphs** - the target's ModBus values stop changing or go stale once it can no longer answer.
- **The Sniffed System Model** - the physical process freezes or drifts as the device drops out of the control loop.
- **Packets** - the flood's own traffic appears, tagged with the *DoS Attack* observer.

## How it works

The attack opens a stream of traffic at the target from background threads and keeps it up until you stop it. A device busy drowning in that traffic has little capacity left for its real job - answering ModBus, driving its actuator - so it falls behind or drops out of the control loop entirely. You can start and stop targets independently, so you can bring one down, watch, then add another.

## Why it's in the app

Not every attack is subtle. A denial-of-service shows a different lesson from spoofing: what happens to a cyber-physical system when a device it depends on simply stops responding - a stuck valve, a frozen reading, a controller acting on stale data. It is the clearest demonstration of *availability* as a security property, right next to the confidentiality and integrity the other actions attack.

## Why its output is what it is

DoS has no readout of its own because its result is measured on the *target*, not the attacker - you read its success in another panel going quiet. The two target fields are there because a realistic denial-of-service often hits more than one host (the device and the AP it answers through), and being able to stop them one at a time lets you isolate which one actually mattered.
