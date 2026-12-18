# Attacker Lab 6: MITM Attacks

## Overview

You've listened (Lesson 1), mapped the network (Lesson 2), redirected traffic through yourself (Lesson 3), and read the registers well enough to say what device you're looking at and what each one means (Lessons 4–5). Every attack so far has been **read-only**: you captured traffic, but you never changed it.

This lesson adds the last and most dangerous piece. An **NFQUEUE hook** (NFQ for short) lets you rewrite a Modbus packet's bytes after the kernel hands it to you and before it goes back out. You stop being a listener. You become a man in the middle who can lie — to the client, to the server, or to both.

Everything you'll do here only works because of Lesson 3. ARP spoofing is what put your machine physically between the client and the server. NFQUEUE is what you do with that position once you have it.

## Objectives

1. Explain what an NFQ hook does that a sniffer cannot.
2. Predict what a system will do before you change a register, using ownership and direction (Lessons 4–5).
3. Change a single Modbus register value in flight using the app's Modifiers panel.
4. Say which side is fooled by a given change, and why.
5. Tell a sensor lie from an actuator lie, in either direction, on sight.
6. Explain why the exact same kind of edit can be loud in one register and invisible in another.

## What You Need

- Completed Lessons 3 (ARP Spoofing) and 4–5 (Modbus Recon, Modbus Models).
- Your device, with ARP spoofing and sniffing ready to restart.
- The register notes you kept from Lesson 5, or the recap table below.

## Background: Two Kinds of Lie, Recapped

Lesson 5 showed you that every register belongs to one side and crosses the network inside one kind of message. That gives every register a kind of lie it's vulnerable to:

- A **sensor lie** changes a *write request*. You are telling the server about a world that does not exist. The server believes you and computes its next command from your fiction.
- An **actuator lie** changes a *read response*. You are telling the client the server said something it never said. The client obeys an order that was never given.

Keep the recap from Lesson 5 handy. Here it is again, with the two HVAC registers this lesson will use added at the bottom:

| Model | Register | Variable | Owner | Carried In | Lie Type |
|---|---|---|---|---|---|
| **Submarine** | 3 | Speed command | Server | Read response | Actuator lie |
| **Submarine** | 4 | Rudder command | Server | Read response | Actuator lie |
| **Submarine** | 10 | X position | Client | Write request | Sensor lie |
| **Submarine** | 11 | Y position | Client | Write request | Sensor lie |
| **Submarine** | 5–7 | Heading (theta) | Client | Write request | Sensor lie |
| **HVAC** | 5 | Room temperature | Client | Write request | Sensor lie |
| **HVAC** | 6 | Heater command | Server | Read response | Actuator lie |

For this lesson, treat the HVAC house as having just these two registers: the room reporting its **temperature** (a sensor lie), and the thermostat answering with a **heater command** (an actuator lie). Everything else about the HVAC house from Lesson 5 still applies.

## Background: From Reading to Writing

A sniffer copies packets to a display and lets the originals go on their way untouched. An **NFQ hook** is different: the kernel actually stops the packet and hands it to your code. Your code can look at it, change any field it likes — including a register value — and then tell the kernel to send it on. Nothing downstream can tell the difference between a packet you left alone and one you rewrote. That is the whole attack.

In the app, this lives in the **Register Table panel**. Turn the hook on from the **Actions panel** (NFQ Hook → Start), then choose a **Register Presets** (HVAC or Submarine) so the table shows the right rows. Each row gets a **Modifiers** box with two controls:

- A **Multiplier**, which scales whatever real value was in the packet (a multiplier of 0 erases it; 2 doubles it).
- An **Override**, which replaces the value outright with a number you choose, no matter what the real sensor or actuator said.

A modifier you leave running does not fire once. It fires on **every** matching packet, cycle after cycle, for as long as the hook is on. That matters a lot more in Lesson 7 than it does here.

## Part 1 — Get Back in the Middle

*Goal: restore the position you built in Lesson 3.*

1. Open the app and the **MITM Attacks** workspace.
2. Open **Actions**. Fill in **Target IP** and **Host IP** the same way you did in Lesson 3.
3. Select **Start** on **ARP Spoof**.

**Need a refresher?** The app's wiki has a step-by-step guide for this. Press the **info** icon at the top right of the screen, or **F1**, and look up **ARP Spoof**.

4. Turn the **sniffer** on and confirm packets are flowing in the console.

**Checkpoint:** I can see live Modbus traffic in the console, same as the end of Lesson 3. ☐

## Part 2 — Predict Before You Touch Anything

*Goal: commit to a prediction for each scenario below before you build anything that could prove you right or wrong.*

Use the recap table. For each one, say what changes on screen, and **who** is fooled: the device that sent the real value, the device that receives your fake one, or both.

**Predict first:** You override the HVAC **heater command** register to CLOSED in every read response, forever, regardless of the real room temperature.

**Predict first:** You override the HVAC **room temperature** register to a freezing value in every write request, regardless of what the thermometer actually reads.

**Predict first:** You override the submarine's **rudder command** register to its hard-left limit in every read response.

**Predict first:** You multiply the submarine's **Y position** register by 0 in every write request.

1. **REQUIRED QUESTION: For each of the four predictions above, write one sentence: what should change, and who is fooled by it?**

## Part 3 — Open the NFQ Hook

*Goal: turn on packet modification without modifying anything yet.*

1. Move to the **Actions** panel. On the **NFQ Hook** box, select **Start**.
2. Move to the **Register Table** panel. In the menu bar, select the **Register Presets** dropdown and choose **HVAC** or **Submarine**.
3. Find the **Modifiers** box for the register you want. Leave the **Multiplier** at 1 and the **Override** blank.

**Checkpoint:** I can see the Modifiers box for my chosen register, and the stripchart has not changed yet. ☐

## Part 4 — Make One Register Lie

*Goal: carry out one prediction from Part 2 and check it against what actually happens.*

1. Pick one of your four predictions. Set its **Override** (or **Multiplier**) value to match what that prediction described.
2. Watch the matching stripchart or visualizer for at least 20 seconds.
3. Open the packet console. Confirm you can see your own forged value going out, and the real value still arriving from the honest side underneath it.
4. Set the Override back to blank before moving on, so the system returns to normal.

### Questions

1. **REQUIRED QUESTION: Did the system do what you predicted? If not, what actually happened, and what did your prediction get wrong about ownership or direction?**
2. **REQUIRED QUESTION: Which device in your scenario kept telling the truth the whole time, never knowing it was being overridden or ignored?**
3. **REQUIRED QUESTION: Was there a moment where the real value and your forged value briefly disagreed on screen before one of them won? What does that tell you about where in the pipe your hook sits?**

## Part 5 — Catalog Who Is Fooled

*Goal: repeat Part 4 for enough registers to see the pattern, and write it down.*

Pick at least four registers across both models (mix sensor lies and actuator lies). For each, force a value, watch what happens, then fill in one row.

| Register | Direction You Changed | Lie Type | Who Is Fooled | What They Did About It |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
| | | | | |

1. **REQUIRED QUESTION: Across your four rows, was it ever the case that *nobody* was fooled — the system just looked broken instead of lied to? What register was that, and why do you think it happened?**

## Part 6 — Silent vs. Visible

*Goal: compare what your own dashboard shows you to what a real attacker would have.*

Your app posts every modification to a screen so you can learn from it. A real NFQ callback does not log anything anywhere by default — it just rewrites bytes and moves on. The only trace it leaves is the one it could not avoid leaving: the packet itself, now carrying a value that disagrees with the device that supposedly sent it.

1. **REQUIRED QUESTION: Name two reasons a student might still want their modification posted to a screen during a lesson, and one reason a real attacker never would.**
2. **REQUIRED QUESTION: If you were the defender and could only watch the network, not either endpoint, what would make you suspicious that a register had been lied to, even without knowing which one?**

## Wrap-Up

You should be able to answer these in your own words:

- What does an NFQ hook let you do that a sniffer cannot?
- What is the difference between a Multiplier and an Override?
- How do you tell whether a given register takes a sensor lie or an actuator lie?
- Why does the same modification look loud in one register and invisible in another?

**The one sentence to remember.** A man in the middle does not need to break the protocol — it only needs to be more convincing than the truth, to whichever side is listening.

## Why This Matters

This is the attack this whole course is built around: a live control loop, running on real hardware, where an attacker who has reached the network can rewrite the values that drive a physical system. Sniffing tells you what is happening. An NFQ hook lets you decide what the other side believes is happening instead. Lesson 7 asks you to stop testing single lies and start using them on purpose.

## Bonus Challenges

- Modify two registers from different models (one HVAC, one submarine) within the same minute, using one Register Presets table at a time. What has to change about your workflow?
- Set an Override, then remove it, then watch how many cycles it takes before the stripchart looks completely normal again. Is the system's memory of your lie longer or shorter than you expected?
- Pick a register with an Override active on only *every other* packet instead of every one. What does that do to the stripchart compared to a steady Override?

## Instructor Notes

- **Timing.** Parts 1–3 (restoring position, understanding the Modifiers panel) run 10–15 minutes. Parts 4–6 (the actual lying, and the catalog table) run 25–30. Plan a checkpoint after Part 3.
- **Common sticking point.** Students conflate Multiplier and Override. A Multiplier of 0 on a register that is normally negative or already zero looks like nothing happened; steer them toward Override for their first few tries so the effect is unambiguous.
- **What the student should take away.** The register table from Lessons 4–5 was not busywork — it is the map you need before you can lie convincingly. A student who tries to force a client-owned register in a read response will find the Modifiers box has no effect, because that message never carries that register in that direction. That failure is itself a useful lesson.

## Answer Key

**Assumptions.** HVAC: register 5 is room temperature (client-owned, write request); register 6 is the heater command (server-owned, read response). Submarine registers as in the recap table above.

- **Heater command forced `CLOSED`:** the room drifts away from setpoint in whichever direction the heater was fighting, because the room (client) obeys a command the thermostat (server) never actually sent. The server keeps computing the correct command and keeps losing the argument.
- **Room temperature forced freezing:** the thermostat (server) is fooled, not the room. It keeps commanding the heater on because it genuinely believes the room is cold, even while the real room temperature (which never reached the server) may be fine or already too hot.
- **Rudder forced hard-left:** the submarine (client) is fooled. It steers hard left regardless of the waypoint, because the server's real, correct rudder command never arrives — only yours does.
- **Y position multiplied by 0:** the server is fooled. It believes the submarine never leaves one row of the map and will keep issuing corrections for a Y error that, from its point of view, never closes.
