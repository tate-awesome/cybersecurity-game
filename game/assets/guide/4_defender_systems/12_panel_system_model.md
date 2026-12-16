# Panel: System Model (Polled)

The **System Model** draws the physical process. On its **Polled** models it draws what the AP reports: the room temperature as the controller has it, or the submarine's real path. It is the quickest way to see whether the system is doing its job.

This is the same panel that the attacker uses. Its sniffed models are covered in the Attacker Systems chapter.

## What gives it data

The **AP Poll**. The polled models are:

- **Polled HVAC Chart** - the room temperature, the target, and the heater over time.
- **Polled Submarine Map** - the submarine and the path it has taken.

## How to read it

**On the Polled HVAC Chart:**

- **Room Temp** (solid line) - the room temperature as the server has it. This is the value the heater decision is based on, so if an attacker changes the reading on its way to the server, the false value shows here.
- **Target Setpoint** (dashed line) - the temperature you asked for.
- **Heater** (stepped line) - ON or OFF, read against the right-hand side.

A healthy system has the solid line hovering around the dashed one, with the heater switching on and off to keep it there. Trouble looks like a solid line that moves away from the dashed one, or one that does not respond to the heater being on or off.

**On the Polled Submarine Map:**

- The boat shows where the submarine is and which way it is pointing. The line behind it is where it has been.
- Move the mouse over the map to read coordinates.

The map does not mark the target, because it draws what the submarine reports and the submarine does not know the target. Look at the AP's page to see where it is meant to be going. Trouble looks like a path that bends away from the target, circles it, or overshoots.

## How to use the buttons

- **Dropdown** (when the panel offers more than one model) - switches which model is drawn.
- **Auto-Switch** (when the panel offers both polled models) - follows the AP, and changes the model when the AP changes systems. Picking a model yourself turns it off.
- The **−** (minimize) button collapses the panel to its title bar.

Lessons about one system have one model, so they have neither the dropdown nor the checkbox.

## Comparing it with a sniffed model

The encryption lessons show a polled and a sniffed model on the same page. Together they tell you what is happening:

| Polled model | Sniffed model | What it suggests                                         |
|--------------|---------------|----------------------------------------------------------|
| Normal       | The same      | An attacker can read your traffic                        |
| Normal       | Nonsense      | Encryption is working                                    |
| Normal       | Not updating  | The attacker is not receiving the traffic                |
| Normal       | Under attack  | The **AP Tunnel** is on, and the attack is being ignored |
| Misbehaving  | Any           | Something is interfering with the control loop itself    |

## How to troubleshoot

- **The model is blank.** Check that **AP Poll** is connected.
- **The submarine is not moving.** It may have arrived. Set a new target on the AP's page.
- **The chart looks flat.** The temperature scale always covers at least 150 degrees, so small changes look small. Read the exact values in the **Packet Log**.

## How it works

The model redraws when a poll brings in something new, so it moves in steps about two seconds apart. The HVAC chart shows the most recent stretch of readings, and the submarine's path builds up for as long as you are connected.

## Why it's in the app

Flags and logs tell you that a number is wrong. The model shows you what that number is doing to the real world: a room that will not warm up, or a submarine heading for the wrong place. It also shows recovery. When you start the **AP Tunnel** during an attack, this is where you see the system come back under control.

## Why its output is what it is

The dashed line on this chart is the *target*, while on the sniffed chart it is what the controller was told. The difference comes from what each side can know. The ModBus traffic between the client and server carries no target, so an attacker who captures it never sees one. The AP knows the target and reports it. The defender can therefore ask a question that the attacker's chart cannot answer: not just "what is happening?" but "is it doing what we asked?"
