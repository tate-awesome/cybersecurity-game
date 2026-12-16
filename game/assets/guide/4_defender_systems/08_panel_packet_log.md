# Panel: Packet Log

The **Packet Log** is a table of the last ten readings from the Access Point, newest at the top. It gives you exact numbers, where the models and graphs give you shapes. Its title reads **Packet Log (last 10)**.

## What gives it data

The **AP Poll**. Despite its name, nothing here was captured off the network. Each row is a set of readings that the AP reported, already decoded. For real captured packets, see the **Packets** panel in the Attacker Systems chapter.

## How to read it

The columns follow whichever system the AP is running.

**HVAC:**

- **Time** - hours, minutes, and seconds since the first reading.
- **Current Temp** - the room temperature as the server has it, after any filtering.
- **Target Temp** - the set point, which the server works toward.
- **Heater** - ON or OFF. The server decides it and the client carries it out.

**Submarine:**

- **Time** - as above.
- **X (m)** and **Y (m)** - the submarine's position, from the client.
- **Theta** - its heading, also from the client.
- **Speed** and **Rudder** - the commands, from the server.

Read down a column to see how one value is changing. Read across a row to see the whole system at one moment.

## How to use the buttons

- **CLIENT / SERVER** - chooses whose report you are reading, in submarine mode. **CLIENT** is the submarine's own record of where it really is and the commands it acted on. **SERVER** is the position the controller believes and the commands it sent. In HVAC mode this is greyed out, because only the server reports those values.
- The **−** (minimize) button collapses the panel to its title bar.

**Switching between CLIENT and SERVER is a tampering check.** Both ends should agree about the same values, allowing for a little noise and delay. If the server's position does not match the submarine's own, or the submarine received a speed the server did not send, then something changed it on the way.

## How to troubleshoot

- **The table is empty.** Check that **AP Poll** is connected.
- **The rows have stopped changing.** The AP may have stopped answering, or the system may have settled. Set a new goal on the AP's page to find out which.
- **The columns are for the wrong system.** The AP is running the other one. See **Connecting to the Access Point**.

## How it works

The panel checks for new readings continuously and redraws when there are some. The app polls about every two seconds. In HVAC mode, each poll adds one row. In submarine mode, one poll can carry several readings, so rows may arrive a few at a time.

## Why it's in the app

Before you can spot a wrong value, you have to know which values exist, where they come from, and how they normally change. The log lays that out in plain numbers, which is why it is in every defender lesson. When a graph looks odd or a flag lights up, this is where you check the figures.

## Why its output is what it is

It keeps ten rows because the log is for checking the present, not for searching the past. **Variable Graphs** keeps the history. The values are already named and scaled because the AP knows what they mean. An attacker has to work that out from raw registers, and seeing the two side by side shows how much easier the job is from the inside.
