# Action: AP Tunnel

Moves the conversation between the client and server onto a different channel. Instead of talking to each other directly over ModBus, they pass their values through the Access Point over HTTP. An attack on the first channel no longer touches the system.

## How to use it

1. Start **AP Poll** first. The command goes through it.
2. Watch the system for a while with the tunnel off, so you know how it normally responds.
3. Press **Start**. The dot turns green, and the AP moves the conversation over.
4. Set a new goal on the AP's page and watch the response over the new channel.
5. Press **Stop** to go back to ModBus.

To see it defeat an attack, run the attack first: start **ARP Spoof** and the **NFQ Hook**, set a modifier in the **Register Table**, and wait for the system to misbehave. Then start the tunnel and watch it recover while the attack is still running.

## What to put in the fields

Nothing. The tunnel is either on or off.

## How to troubleshoot

- **It turns green, but the system still misbehaves.** Give it time. A room that has overheated or a submarine that is off course has to recover physically, even when its data is good again. Also check that **AP Poll** is connected.
- **It says off, but you left it on.** The submarine's tunnel setting is not included in the AP's reports, so after the app restarts the card cannot tell. Press **Start**, then **Stop** if you want to be sure that it is off.
- **It was on, and now it is off.** The HVAC and the submarine keep separate tunnel settings. If the AP changed systems, the card is showing you the other one.
- **The readings have stopped completely.** Something may be blocking the ModBus connection. See *Why its output is what it is*.
- **The NFQ Hook card is missing.** Open **Sort Cards** on the Actions panel and tick it.

## Where to read the output

- **The Polled model** - the temperature returns to its target, or the submarine returns to its course.
- **Flags** - the submarine's flags are switched off while the tunnel is on, so a grey flag here does not prove that the attack has stopped. The HVAC flag keeps checking.
- **Packet Log** - watch how often new submarine readings arrive. The devices report to the AP every 2 seconds normally, and about 20 times a second while the tunnel is on.
- **Register Table and the Sniffed models** - these keep updating. The devices still send ModBus packets with the tunnel on, and your attack still changes them, but the devices no longer act on what those packets say.

## How it works

A **communication channel** is the path that information takes. A **communication protocol** is the set of rules both ends follow on that path: how data is laid out, how devices are addressed, who speaks when, and what counts as an error. The lab has two of each:

|              | Channel 1 (normal)                           | Channel 2 (AP Tunnel)             |
|--------------|----------------------------------------------|-----------------------------------|
| Path         | Client and server, directly                  | Client and server, through the AP |
| Protocol     | ModBus TCP                                   | HTTP                              |
| Port         | 502                                          | 80                                |
| A message is | A function request: read or write a register | A method: GET or POST             |
| A reply is   | An acknowledgement, with data if asked       | A status code, with data if asked |

Both run over TCP, so both open a connection with the same handshake and close it the same way. The information they carry is also the same - temperature and heater, or position, speed, and rudder. Only the route and the rules change.

## Why it's in the app

Detecting an attack does not stop it. When a channel is compromised, the quickest way to get a system working again is often to stop using that channel. Engineers plan for this by building in **redundancy**: a second path that does not share the first one's weaknesses. This card is that plan, reduced to one button.

## Why its output is what it is

The tunnel works because the attack was built for ModBus. The **NFQ Hook** goes on rewriting ModBus registers, but the client and server now take their values from the AP and ignore those registers. The attacker's own screen can look like a success while the system runs normally.

The tunnel protects against *altered* values, not a cut connection. The client still needs its ModBus connection to the server to keep running, so an attack that blocks that traffic completely can stop the system even with the tunnel on.

That is not the same as being unbreakable. HTTP is not encrypted either, and an attacker who learned the new channel could go after it too. Redundancy buys time and makes an attack cost more. It works best alongside the other defenses, not in place of them.
