# Overview

This chapter covers the defender side of the lab: the **Actions** that protect the control system and the panels that tell you whether it is healthy. Most of what you see here comes from the Access Point (the **AP**) itself, not from traffic you captured.

## The defender's role

You are responsible for a control system that has to keep working while someone may be interfering with it. A control system is a loop: the **client** (the house or the submarine) reports its state, the **server** (the controller) decides what to do about it, and the client carries that out, over and over. Every trip around the loop crosses the air, and that crossing is where the system can be attacked.

So the work comes in four parts, and the lessons follow them, each one first on the HVAC and then on the submarine:

- **Know the system.** Learn which device each value comes from, where it is sent, and what normal looks like (lessons 1 and 2).
- **Hide the data.** Encrypt the values in transit, so that capturing them tells an attacker nothing useful (lessons 3 and 4).
- **Detect tampering.** Predict what the system should do next, and raise a flag when it does something else (lessons 5 and 6).
- **Route around the attack.** Move the loop onto a second communication channel when the first one is compromised (lessons 7 and 8).

## How the defender gets information: polling

You do not have to intercept anything. The **AP Poll** action asks the AP for its data every couple of seconds, and the AP answers with the values both devices report, the current settings, and the state of its error-detection flags. Every defender panel reads from that one answer.

Polling also works the other way. When you turn on encryption or move a filter slider, the same connection carries the command to the AP. That makes **AP Poll** the first card to start in every defender lesson: without it the panels are empty and the controls have nothing to talk to.

## What each defense protects

|                     | Encryption                            | Kalman filter and flags              | AP Tunnel                                      |
|---------------------|---------------------------------------|--------------------------------------|------------------------------------------------|
| Question it answers | Can they read it?                     | Has something been changed?          | Can we keep working anyway?                    |
| What it does        | Scrambles values with a shared key    | Compares readings to a prediction    | Sends the loop through the AP over HTTP        |
| Security property   | Confidentiality                       | Integrity                            | Integrity                                      |
| What it does not do | Stop packets being altered or dropped | Stop the attack - it only reports it | Hide the data, or survive a blocked connection |

No single column is enough. Each defense covers a gap that another one leaves, which is why the lessons build them up one at a time.

## Which panels use which

**Polled - the defender panels in this chapter:**

- **Packet Log** - the last ten readings from the AP, as a table.
- **Variable Graphs** - each variable's history, from every source that reports it.
- **Filters** - the noise and threshold settings for the Kalman filter and the flags.
- **Flags** - the error-detection flags, and the Kalman filter's on/off toggle.
- **System Model**, on its *Polled* models (Polled HVAC Chart, Polled Submarine Map).

**Sniffed - attacker tools that some defender lessons borrow:**

- The encryption lessons add **NMap**, **ARP Spoof**, **Traffic Sniff**, and a **Sniffed** model, so you can see your own system the way an attacker does.
- The communication channel lessons add those actions plus the **NFQ Hook** and the **Register Table**, so you can attack your own system and then defend it.

Those tools are covered in the Attacker Systems chapter and work the same way here. The action cards do too: see **The Actions Panel** in that chapter for what the dots and buttons mean.
