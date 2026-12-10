# Action: ARP Spoof

Puts your machine in the middle of two devices' conversation. Once it is running, their traffic flows through you instead of straight to each other - the position you need before you can read or rewrite it.

## How to use it

1. Find your two targets' addresses first (see **NMap** and the **Hosts** panel). Usually one is the control device and the other is the Access Point.
2. Put one address in **Target IP 1** and the other in **Target IP 2**.
3. Press **Start Spoofer**. The dot goes yellow while it resolves the two targets' hardware addresses; once both answer, it turns green and traffic between them starts passing through you.
4. Press **Stop Spoofer** to end it - this also restores the targets' ARP tables so the network goes back to normal.

While it resolves the targets the button reads **Cancel**, so you can call it off if a target never answers.

## What to put in the fields

- **Target IP 1** and **Target IP 2** - the IP addresses of the two devices whose traffic you want to sit between. Order does not matter. The common pairing is the control device and the AP (often something like `192.168.4.2` and `192.168.4.1`/`.10` on the lab network), because that is the conversation the physical process runs over.

## How to troubleshoot

- **Dot stays yellow, never greens.** One of the targets is not answering - check the addresses against the Hosts panel, and that both devices are actually up. After a while it gives up on its own.
- **No traffic appears once it's green.** The two devices may not be talking right now, or you spoofed the wrong pair. Make sure both targets are the ends of a real conversation (the control device and the AP, not two bystanders).
- **Button won't start.** Both fields must be filled.
- **Want out cleanly.** Stop the spoofer (or **Stop All Actions**); it restores the ARP tables so you do not leave the network poisoned.

## Where to read the output

ARP Spoof does not have a display of its own - it changes *what you can see* elsewhere:

- **Packets** - the intercepted traffic appears, tagged with the *ARP Spoof* observer.
- **Register Table / Register Graphs / the Sniffed System Model** - once the control device's ModBus traffic is flowing through you, these decode and show it.
- The ARP status log notes when interception becomes active.

## How it works

ARP is how devices on a network learn which hardware address owns an IP. The spoofer keeps telling each target that *your* machine's hardware address owns the other target's IP, so each sends its traffic to you; you forward it on, so the conversation still works and neither side notices. It turns on IP forwarding for you, re-asserts the lie on a timer, and when it stops it sends the real answers back so the targets relearn the truth.

## Why it's in the app

Sniffing alone only shows you traffic that already crosses your card - broadcast chatter and your own. The interesting traffic, the ModBus between the controller and the device, flows directly between them and never reaches you. ARP Spoof is what redirects that conversation through you, turning a passive listener into a man-in-the-middle. It is the hinge between recon and interference.

## Why its output is what it is

It has no panel of its own because its whole effect is to *feed the other panels*. The yellow "resolving" phase is honest: man-in-the-middle only works once you know both targets' hardware addresses, and until both reply you are not actually intercepting anything - so the card waits on green rather than claiming success early. Restoring the ARP tables on stop is deliberate: leaving a network poisoned would break it for everyone.
