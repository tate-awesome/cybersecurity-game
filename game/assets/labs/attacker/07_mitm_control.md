# Attacker Lab 7: MITM Control

## Overview

In Lesson 6 you forced a single register and watched what happened. That was enough to test a prediction, but not enough to call yourself in control of anything. This lesson asks for more: pick an end state you want the system to reach — the room cooking, the submarine spinning in place — and make it happen on purpose, and keep it happening.

That second part is the hard one. The client and server in this course run their control loop **20 times a second**: every 50 milliseconds, the controller reads the world, decides what to do, and sends a fresh command. It has no memory of your last lie and no idea you exist. If you fire one forged packet and walk away, the very next real cycle quietly erases it. Driving the system somewhere and keeping it there is a different skill from the one-shot edits of Lesson 6.

## Objectives

1. State a goal state in plain language, then translate it into a specific register, direction, and value.
2. Explain why a single forged packet does not stick against a live control loop, and what has to change about your approach because of it.
3. Use the Modifiers panel's standing Multiplier or Override to sustain a lie across many cycles, not just one.
4. Drive the HVAC house to a chosen extreme and hold it there.
5. Drive the submarine into a chosen abnormal motion and hold it there.
6. Judge your own attack for subtlety, and describe what a stealthier version would look like.

## What You Need

- Completed Lesson 6 (MITM Attacks).
- ARP spoofing, sniffing, and the NFQ hook all working.
- The register recap table from Lesson 6.

## Background: Why One Packet Is Not Enough

Call a single forged packet an **open-loop** push: you nudge the system once and walk away, hoping nothing corrects it. That only works if nothing is watching — which is almost never true here, because both the client and the server recompute their state from scratch on every tick.

Call a standing Override a **closed-loop fight**: you are not pushing the system once, you are *continuously* overruling whatever the honest side keeps trying to say, forever, for as long as your hook runs. That is the normal case for everything in this lesson. The controller is not broken and it is not giving up — it is still issuing the correct command every single cycle. You are simply in the one position, between the wire, where you get to overrule it before anyone downstream can hear it.

This is why Lesson 6 had you clear your Override after each test. Leaving one in place was a glimpse of this lesson's whole point: a lie that outlasts a single packet.

## Background: Picking a Goal State

A goal state is a plain-English description of what a bystander watching the visualizer, with no access to any console, would see. Two are offered below, one per model. Pick at least one; both if you have time.

| Model | Goal State | What a Bystander Would See |
|---|---|---|
| HVAC House | Heat maxed out | The heater stays on no matter how hot the room gets. |
| HVAC House | Freeze out | The heater stays off no matter how cold the room gets. |
| Submarine | Spinning in circles | The boat never heads for the waypoint; it just turns. |
| Submarine | Dead in the water | The boat sits still regardless of where the waypoint is. |

## Part 1 — Choose Your Target and Your Goal

*Goal: pick one model and one goal state, and say what you expect it will take.*

1. Open the app and the **MITM Control** workspace.
2. Pick **HVAC** or **Submarine**, and one goal state for that model from the table above.
3. Write one sentence describing the end state you want a bystander to see, in your own words, without naming a register yet.

## Part 2 — Work Backward From the Goal

*Goal: turn your goal state into a register, a direction, a value, and a lie type, using Lesson 6's recap table.*

**Predict first:** For **heat maxed out**: which register do you force, in which direction, and what value? Is it a sensor lie or an actuator lie?

**Predict first:** For **spinning in circles**: which register do you force, in which direction, and what value? Is it a sensor lie or an actuator lie?

1. **REQUIRED QUESTION: Write your answers to both predictions above as a one-row plan: Register → Owner → Direction → Value → Lie Type. Check it against the recap table before you move on.**

## Part 3 — Sustain the Lie

*Goal: prove your Override survives more than one cycle, before you aim it at a goal.*

1. Confirm the **NFQ Hook** is started and the right **Register Presets** table is showing.

**Need a refresher?** The app's wiki has a step-by-step guide for this. Press the **info** icon at the top right of the screen, or **F1**, and look up **NFQ Hook**.

2. Set an **Override** on any one register you are not using for your goal, as a test.
3. Watch its stripchart for a full 30 seconds without touching anything else.

**Checkpoint:** I can hold a register at my chosen value for 30 seconds straight without it drifting back toward the truth. ☐

4. Clear that test Override before continuing.

## Part 4 — Max the Heat (HVAC)

*Goal: drive the HVAC house to the heat-maxed-out goal state and hold it there.*

1. Set the **Register Presets** table to **HVAC**.
2. Using your Part 2 plan, set the Override that should force the heater on continuously.
3. Watch the room-temperature stripchart for at least two full minutes.

**Predict first:** Will the room temperature line ever level off on its own while your Override is running, or only if you stop it?

4. Once you are convinced the heat is holding, clear the Override and watch the room return to normal control.

- **REQUIRED QUESTION: How long after you cleared the Override did the system look normal again? What does that delay tell you about how fast this particular control loop can correct a lie once it is no longer being told one?**

## Part 5 — Make the Submarine Spin

*Goal: drive the submarine to the spinning-in-circles goal state and hold it there.*

1. Set the **Register Presets** table to **Submarine**.
2. Using your Part 2 plan, set the Override that should pin the rudder command hard to one side, continuously, regardless of the waypoint.
3. Watch the submarine visualizer for at least 30 seconds.

- **REQUIRED QUESTION: Did the boat's speed change at all while it was spinning? Why would an attacker who only controls the rudder register not expect the speed to change too?**

4. Clear the Override and watch the submarine resume heading for the waypoint.

## Part 6 — Think Like a Master Attacker

*Goal: judge your own work, not just the system's.*

Everything you forced in Parts 4 and 5 was an extreme, obvious value: fully on, fully off, hard over. That is the fastest way to prove an attack works, and the easiest kind for anyone watching a stripchart to notice. A steadier hand could do real damage while looking, at a glance, like ordinary noise.

**Keep the change smaller than the noise**, and nothing that just compares a reading to a threshold can tell your lie apart from an honest, slightly noisy system — without also flagging perfectly innocent readings just as often.

1. **REQUIRED QUESTION: Describe one change to your HVAC or submarine attack that would get you most of the way to your goal state while looking, on a stripchart, like normal variation rather than a sudden jump.**
2. **REQUIRED QUESTION: Why would a master attacker usually prefer a slow drift over an instant jump to the goal state, even if the slow drift takes much longer to get there?**

## Wrap-Up

You should be able to answer these in your own words:

- Why does a single forged packet fail to hold a live control loop in any state at all?
- What is the difference between an open-loop push and a closed-loop fight?
- For your chosen goal state, which register did you force, and was it a sensor lie or an actuator lie?
- Why does an obvious, extreme lie get easier to spot the longer it runs?

**The one sentence to remember.** Controlling a system from the middle is never one good lie — it is the discipline to keep telling it, cycle after cycle, for as long as you need it believed.

## Why This Matters

This is the end of the line for what a man in the middle can do to a control system: not just reading its secrets, and not just testing a single forged value, but steering it, continuously, toward a state its own operators never chose. Every defense you will meet later in this course exists because of exactly what you just did here.

## Bonus Challenges

- Drive both models to a goal state in the same session, switching Register Presets between them, without losing either Override.
- Pick a goal state that needs two registers forced at once (for example, spinning while also reporting a fake, stationary position). What is harder about keeping two lies straight instead of one?
- Time how long it takes a bystander (a classmate who has not seen your screen) to notice something is wrong, comparing an extreme Override to a slow drift toward the same goal.

## Instructor Notes

- **Timing.** Part 3 (proving persistence) is short but important — do not let students skip straight to Parts 4–5 without it, or the closed-loop idea never lands. Budget 10 minutes for it, 30–35 for Parts 4–6 combined.
- **Common sticking point.** Students sometimes clear an Override and expect the system to still be broken. Use that moment: the fast recovery is proof the system was never actually damaged, only lied to, which is the whole distinction this lesson is built on.
- **What the student should take away.** Sustaining an attack is a different skill from finding one. A student who can hold a goal state for two minutes without thinking about it has internalized the closed-loop idea; one who keeps re-setting the Override by hand has not yet.

## Answer Key

- **Heat maxed out:** Override the heater command register (server-owned, read response) to the ON/open value, continuously. An actuator lie.
- **Spinning in circles:** Override the rudder command register (server-owned, read response) to its hard-over limit, continuously, while speed is left alone. An actuator lie.
- **Recovery time after clearing an Override:** typically one to a few control-loop ticks (well under a second of simulated time), since the controller was computing the correct command the entire time and simply had it overruled.
- **Why speed does not change when only the rudder is forced:** the rudder and speed commands are separate registers, computed and sent independently. Forcing one does not touch the other unless the attacker forces both.
