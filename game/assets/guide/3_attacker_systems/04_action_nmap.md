# Action: NMap

Scans the network you are on for live devices and tells you their addresses. This is your first look at who is out there - the map you work from before you pick a target.

## How to use it

1. Connect to the device's network first (see **WiFi Switch**).
2. Press **Map Network**.
3. The button reads **Scanning…** and is greyed out while the scan runs - a scan finishes on its own, so there is nothing to stop. When it is done the card resets and a report arrives.

There are no fields to fill: the scan works out your own address and sweeps the network you are on.

## What to put in the fields

Nothing - NMap has no entries. It finds the subnet from your current connection automatically.

## How to troubleshoot

- **"the nmap program was not found."** The underlying `nmap` tool is not installed on this machine. Scanning needs it.
- **"Could not determine local IP address (no network connection?)."** You are not actually on a network. Connect to the device's AP first.
- **Scan finds nothing.** Make sure you are on the device's network, not your home one - a scan of the wrong network finds the wrong devices (or none that matter).

## Where to read the output

- **A report** (a toast in your notifications) - the whole scan as one card: your local IP, the subnet it swept, and a table of every active host with its IP, MAC, state, and nickname.
- **The Hosts panel** - the scan auto-nicknames the devices it finds, so they appear there named rather than as bare MAC fragments. It always names two: **Local** (this machine) and **Access Point** (the network's `.1`, the AP you are connected through).
- **The Packets panel** - the scan's own traffic shows up tagged with the *NMap* observer, if you want to see the probes themselves.

## How it works

The scan runs on a background thread so it cannot freeze the app; the button's status flips back on its own when the thread finishes, whether it succeeded or failed. It discovers your local interface's address, derives the subnet, sweeps it for hosts, and then writes nicknames for what it found into your preferences - which is why those names then turn up everywhere a device is shown.

## Why it's in the app

You cannot attack what you cannot find. Before ARP Spoof or a DoS, you need the target's address, and before that you need to know which addresses are even in use. NMap is the recon step that turns an empty Hosts panel into a labelled map.

## Why its output is what it is

The result is a single report, not a line-per-host trickle, because a scan is one event with one answer - a table you read once, not a stream you watch. The automatic **Local** and **Access Point** nicknames are there because those two are in every scan and you will refer to them constantly; naming them for you means the Hosts panel and packet columns read in plain language from the first scan onward.
