# Attacker Lab 5: Modbus Models

## What This Lesson Is For

By the end of this lesson you can look at a live Modbus stripchart and say what the client and the server just calculated, and you can predict what the system will do when a value is changed in flight.

You already know how one Modbus control cycle moves across the network. This lesson looks at what the numbers inside those packets mean. You will work with two simulated systems, a **submarine** steering to a waypoint and an **HVAC house** holding a temperature, and use both to learn the control ideas behind them.

After this lesson you should be able to:

- Say which device owns each register and which packet carries it.
- Describe the client's job (calculate world state) and the server's job (calculate commands).
- Explain, in control terms, why each system behaves the way it does when nobody is attacking it.
- Predict the result of setting a register to 0 or 200 before you do it, and explain why.
- Explain why sensor noise makes a small data modification hard to detect.

**Before you start:** you need Lessons 1 to 4 (the control cycle, ARP spoofing, sniffing, and NFQ modification). Everything here is observation-first. You will watch the system run correctly before you break it.

## The Control Loop: Who Calculates What

In every tick the **client** (the Master ESP32) calculates the *world*, and the **server** (the Slave ESP32) calculates the *commands*. Modbus carries one set of numbers in each direction.

| | Client (Master) | Server (Slave) |
|---|---|---|
| Plays the role of | The physical world: the boat or the house | The controller and its actuator interface |
| Calculates | World state: position and heading, or room temperature | Commands: speed and rudder, or heater open/closed |
| Needs as input | The latest command | The latest world state |
| Modbus job | Reads commands, writes state | Answers reads, accepts writes |
| Register ownership | Owns the state registers | Owns the command registers |

The PLC can run the same controller math instead of the Slave (older builds did). The lesson is the same either way: something calculates commands from state, and something else calculates state from commands.

### One Tick, Step by Step

At 20 Hz a tick is 50 ms. Each tick has four steps, which are the four packets of the control cycle you already know.

1. **Read request.** The client asks the server "what is the command?" The server answers with the command it calculated last tick. *The data is in the response, so the server controls it.*
2. **World update.** The client applies that command to its model and calculates the next world state. For the submarine this is a movement step. For the house it is a temperature step.
3. **Write request.** The client tells the server "the state is now this." *The data is in the request, so the client controls it.*
4. **Controller update.** The server compares the state to its goal and calculates the next command. It sends back a short "OK" and holds the command for the next read.

Two things follow from this order. The command used in tick *n* was calculated from the state of tick *n* minus 1, so the loop always has about one tick (50 ms) of built-in delay. And the loop is closed: the command changes the state, and the state changes the next command.

### Two Kinds of Lie

Because each direction carries a different kind of number, an attacker in the middle can lie in two different ways.

| | Modify the... | What the lie fools | Called here |
|---|---|---|---|
| Read response (server to client) | Command | The *world*: it obeys an order the controller never gave | Actuator lie |
| Write request (client to server) | State | The *controller*: it decides based on a world that does not exist | Sensor lie |

Keep this table in mind for every prediction in this lesson. The first question to ask about any modification is always: which direction is it in, and who believes it?

## Registers and Who Owns Them

A register belongs to whoever calculates it. Read exchanges carry **server-owned** data in the response. Write exchanges carry **client-owned** data in the request. That tells you exactly which packet to modify for a given variable.

| Model | Register | Variable | Owner | Carried in | Lie type |
|---|---|---|---|---|---|
| Submarine | 3 | Speed command | Server | Read response | Actuator |
| Submarine | 4 | Rudder command | Server | Read response | Actuator |
| Submarine | 10 | X position | Client | Write request | Sensor |
| Submarine | 11 | Y position | Client | Write request | Sensor |
| Submarine | 12 | Heading (theta) | Client | Write request | Sensor |
| HVAC | 5, 6, 7 | Room temperature and control state | Temperature: client. Heater command: server | Temperature: write request. Heater command: read response | Sensor (temperature), actuator (heater) |

### Raw Value Versus Real Value

The network carries **raw** integers. The stripchart shows **real** values after the register's *factor* is applied. They can differ a lot.

- Submarine positions travel as millimetres. A raw 200 is 0.2 m. A real 200 m is a raw 200000.
- The preset (Submarine or HVAC) sets the factor, the units and the nickname for each register, so the stripchart reads in meters and degrees Fahrenheit instead of bare integers.

In this lesson, "set a variable to 0 or 200" always means the **real** value after the factor, unless a question says raw. Pick the right preset first, or your chart will be labelled with the wrong units and your intuition will be wrong with it.

## Model 1: The Submarine Map

The submarine steers to a waypoint on a 200 m by 200 m field. In the reference runs the waypoint is (100, 100), and the boat settles there and jitters slightly around it.

### What the Server Calculates (The Controller)

The server knows the waypoint and the state the client last wrote (position and heading). It calculates:

**Distance:** it works out the straight-line gap between the boat and the waypoint.

**Desired heading:** it works out the direction from the boat to the waypoint.

**Speed command:** speed is 0.1 times the distance, capped at 50 m/s, and zero once the boat is within 5 m.

**Rudder command:** the rudder turns in proportion to the gap between the heading the boat wants and the heading it has, limited to 60 degrees either side.

In words: **go faster the farther away you are, point at the waypoint, and stop when you are within 5 m.** With the speed gain of 0.1, a boat 100 m away is told to go 10 m/s, and a boat 20 m away is told to go 2 m/s.

### What the Client Calculates (The World)

The client reads the speed v and rudder angle delta, then moves the boat one tick with a kinematic bicycle model (wheelbase L = 0.07, heading gain K_theta = 0.6):

**Movement step:** each tick the boat moves forward along its heading by its speed times 50 ms, and the rudder turns its heading, faster when the boat is going faster.

In words: **the boat moves along its heading at the commanded speed, and the rudder turns the heading, faster when the boat is moving faster.** The client then writes X, Y and theta (as millimetres) back to the server.

⚠ Author to confirm: the exact turn-rate expression and the units of the rudder error in Master v11 / Slave v16. The structure above is what students need. The constants may be scaled in firmware.

### What the Visualizer Shows

- The boat is drawn at its position, pointing along its heading, with a path trail behind it.
- **Two boats, two colors.** One color is the *incoming* data (what the sender originally sent). The other is the *outgoing* data (what the receiver is given after your modification). Outgoing is drawn on top. If you modify nothing, the two boats sit exactly together, so you only see one.
- The rule of thumb: the top boat is what the recipient believes. The hidden one is the truth as the sender had it.
- The map covers 0 to 200 on both axes, so a value of 0 or 200 is the edge of the world.

### What a Healthy Run Looks Like

1. The boat starts away from the waypoint, turns toward it, and moves fast.
2. As it nears the waypoint it slows down, because speed is proportional to distance.
3. Inside 5 m the speed command drops to zero and the boat stops. It does not park perfectly. It scribbles in a small cluster around the waypoint because of noise and because each tick works from slightly old data.

### Try This

Reset the system several times and move the waypoint to different places. Before each run, say out loud which way the boat will turn first and roughly how fast it will go at the start. Then watch.

## Model 2: The HVAC House

The house is a room with an **always-open cold window** and a **heater with a controllable vent**. The window constantly pulls the room toward the outside temperature. The heater pushes it up when the vent is open.

### What the Client Calculates (The World)

Each tick the client reads the heater command and updates the true room temperature T:

**Temperature step:** each tick the room loses heat to the window, faster the colder it is outside compared to inside, and gains heat if the vent is open.

How fast the window leaks heat and how strong the heater is are fixed properties of the house. For the system to be controllable the heater must beat the window: with the vent open the room trends to a temperature **above** the comfortable band, and with the vent closed it trends to one **below** it. The client then writes T to the server.

### What the Server Calculates (The Controller)

The server uses **on/off control with hysteresis** (also called bang-bang or thermostat control). It has two thresholds, a low one and a high one:

- If the temperature it receives drops below the **low** threshold, the room is *too cold*. It commands the vent **open**.
- If the temperature it receives rises above the **high** threshold, the room is *too hot*. It commands the vent **closed**.
- Between the two thresholds it **changes nothing** and keeps its last command.

⚠ Author to confirm: the low and high threshold values and the heater and window constants in the firmware. This lesson uses placeholders and names them T_low and T_high.

### What the Visualizer Shows

| Thing on screen | What it represents | Who created it |
|---|---|---|
| Temperature inside the room | The **actual** room temperature | Client (the world) |
| Temperature outside the room, with "too hot!" or "too cold!" | The temperature the server **received**, and its verdict | Server (the controller) |
| CLOSED / OPEN sent command | The control state the server **sent** | Server |
| Heater vent in the room (waves on or off) | The control state the client **received** and is obeying | Client |
| Blue waves from the window | The constant heat loss | The environment |

The color of the sent command shows what it is asking the room to do: red means it is commanding the room to heat, and blue means it is commanding the room to cool. If the inside temperature and the outside "received" temperature differ, the sensor was modified. If the sent command and the vent disagree, the command was modified.

### Same Number, Different State

The reference screenshots both show **77°F**, once labelled "too hot!" with the sent command CLOSED, and once labelled "too cold!" with the sent command OPEN. That is hysteresis on screen. 77°F sits inside the band between the thresholds, so the controller's answer depends on which threshold it crossed last, not on the number alone. The system remembers.

### What a Healthy Run Looks Like

1. The room cools, because the window is leaking heat.
2. It crosses T_low. The server commands OPEN, and the vent starts heating.
3. The room warms past the middle of the band, still heating, because the controller waits for T_high.
4. It crosses T_high. The server commands CLOSED, and the room starts cooling again.
5. The temperature saw-tooths up and down inside and slightly beyond the band, forever. A steady cycle is the correct behavior here, not a fault.

## Control Theory in These Two Systems

A control system keeps a physical quantity near a goal by measuring it and acting on the difference. Both models are small, complete examples. Use this table as a glossary, then read the notes under it.

| Idea | Plain meaning | In the submarine | In the HVAC house |
|---|---|---|---|
| Plant | The thing being controlled | The boat (simulated by the client) | The room (simulated by the client) |
| Sensor | How the controller learns the state | X, Y, theta written by the client | Temperature written by the client |
| Controller | Decides what to do | Server: speed and rudder math | Server: thermostat thresholds |
| Actuator | Does the doing | Speed and rudder commands | Heater vent open or closed |
| Setpoint | The goal | The waypoint (X_t, Y_t) | The comfortable band |
| Error | Goal minus measurement | Distance and heading error | How far outside the band |
| Feedback | Output flows back to the input | Move, so the distance changes, so speed changes | Heat, so temperature changes, so vent changes |
| Gain | How hard the controller reacts per unit of error | K_ps = 0.1 and K_p,rudder = 0.05 | No gain: it is all or nothing |
| Deadband | A zone where the controller does nothing, on purpose | The 5 m stop tolerance around the waypoint | Not used |
| Hysteresis | The answer depends on history as well as the input | Not used | Separate on and off thresholds |
| Saturation | An output has a hard limit | Rudder at plus or minus 60 degrees, speed at 50 m/s | The vent is only open or closed |
| Delay | Lag between cause and effect | One 50 ms tick, plus network time | Slow: the room takes a long time to change |

### Feedback: Negative Is What Keeps It Stable

Both loops use **negative feedback**: the controller reacts to cancel the error. When the boat is far from the waypoint the controller commands speed, which reduces the distance, which reduces the speed. A loop with this shape settles by itself. An attacker who corrupts what flows around the loop can turn it against itself, and that is the point of the challenges below.

### Open Loop Versus Closed Loop

With feedback, a bad value is corrected on the next tick. Without feedback, a bad value just keeps acting. If an attacker freezes the position the controller sees, the controller can no longer observe the effect of its own commands. The loop is **effectively open**, so the system runs away. Look for this in every sensor lie.

### Gain: How Loud the Controller Shouts

- **Low gain** reacts gently. It is slow, and may stop short of the goal if there is any friction.
- **High gain** reacts strongly. It is fast, but overshoots, and with delay in the loop it can oscillate or go unstable.
- A **modifier multiplier** on a register acts like changing a gain you were never meant to touch. Multiplying the position the controller sees changes where it believes the goal is relative to the boat.

### Deadband Versus Hysteresis

Students often mix these up. A **deadband** is a zone around one setpoint where the output is zero. A **hysteresis** loop has two different switching points, so the output depends on which way the input was heading when it crossed. Both stop a controller from chattering, but they do it differently: the submarine stops moving inside its deadband, and the thermostat keeps its previous state inside its band.

### Saturation, Sampling and Delay

- **Saturation** means that past some point, asking for more does nothing. A forced value of 200 in a register can exceed what the real actuator could ever do, and the defender's "out of bounds" flags exist to catch this.
- **Sampling** means the world is only updated 20 times a second, so fast changes are seen late.
- **Delay** in a loop reduces its stability margin. A slow room tolerates delay well. A fast boat does not.

## Lab Instructions

Work through these in order. Do the observation steps with no modification enabled. You are a silent observer first.

1. **Start spoofing and sniffing.** Turn on ARP spoofing and the sniffer so the Master and Slave traffic flows through you. Confirm packets are arriving in the console before moving on.

**Need a refresher?** The app's wiki has a step-by-step guide for this. Press the **info** icon at the top right of the screen, or **F1**, and look up **ARP Spoof**.

2. **Find the model visualizer.** On the right side you will see a large picture. This is the *model visualizer*, an animation driven by the live state of the system. It reads its data **by register number**, so if the visualizer's model does not match the system on the network, it will look wrong or not move at all. A wrong picture does not mean the network is broken.
3. **Choose the visualizer.** Use the dropdown at the top of the panel to switch between the Submarine Map and the HVAC House. Pick the one that matches the system you are connected to.
4. **Choose the matching register preset.** Switch your register settings to the Submarine or HVAC preset. This gives the stripcharts the right units and variable names. Check the factor and units column for every register you care about.
5. **Submarine Map.** Read the section above, then:
    1. Identify the incoming boat and the outgoing boat. With no modification they overlap exactly.
    2. Reset the system three times and watch the first 10 seconds of each run. Sketch the path.
    3. Move the waypoint to the four corners of the field in turn. For each, predict the first turn direction, then check.
    4. On the stripchart, find the speed command. Confirm it shrinks as the boat approaches the waypoint, and that it hits 0 inside 5 m.
6. **HVAC House.** Read the section above, then:
    1. Watch two full heating cycles. Write down the temperature each time the sent command changes color.
    2. Find a moment when the temperature inside the room and the temperature outside it are different. Explain why (hint: one tick of delay).
    3. Find two moments with the same temperature but different sent commands. Explain it using hysteresis.
7. **Connect it to the packets.** For every register you watch, write down whether it is server-owned or client-owned, and which packet in the control cycle carries it.
8. **Work through the challenges.** Then, and only then, enable modification and run your predictions.

## Quick Prediction Challenges

Before you enable any modification, fill in the last column of the table. Write a short reason, not just an answer. Then run each one and compare. Use real values (after the factor), and let the boat settle at the waypoint (100, 100) first.

These are the first-pass predictions. The full tables, with every combination of 0 and 200, the noise experiments and the harder puzzles, are in Lesson 6.

| # | Model | Modification | Packet changed | Who is fooled | Your prediction and reason |
|---|---|---|---|---|---|
| 1 | Submarine | Position X sent as 0 | Write request | | |
| 2 | Submarine | Position Y sent as 200 | Write request | | |
| 3 | Submarine | Speed command forced to 0 | Read response | | |
| 4 | HVAC | Temperature sent as 0 | Write request | | |
| 5 | HVAC | Temperature sent as 200 | Write request | | |
| 6 | HVAC | Command forced closed | Read response | | |

### Questions

1. **REQUIRED QUESTION: For two registers in each model, say whether the server or the client owns it, and which packet carries it.**
2. **REQUIRED QUESTION: From the stripcharts, estimate how many m/s of speed the controller commands for each meter of distance from the waypoint.**
3. **REQUIRED QUESTION: In rows 1 and 2, which boat on the submarine visualizer moves and which stays still? Which one is the incoming boat?**
4. **REQUIRED QUESTION: Watch the settled boat for 30 seconds and estimate how big the jitter is. You will need that number in Lesson 6.**

## Noise, and Why It Hides Attacks

Real measurements are never exact. **Noise** is the small random error added to a value every time it is measured or transmitted. You have already seen it: the submarine does not park on the waypoint. It scribbles in a small cluster around it, and a long trip leaves a jagged path instead of a smooth line.

### Where the Noise Comes From

- **Measurement noise.** Sensors jitter. When the PLC is in the loop, positions travel as PWM, then an analog voltage, then an ADC reading. Every stage adds error. Moving the control math into the Slave firmware (v16) removed that chain for exactly this reason.
- **Timing noise.** The Slave measures the PLC's PWM output with edge interrupts and microsecond timers. A tiny timing error becomes a tiny speed error.
- **Feedback.** The controller reacts to noisy input with a noisy output, which makes the boat wobble, which makes the next measurement noisier. Noise goes around the loop.

### Why Noise Makes Modification Hard to Detect

A defender decides "is this value wrong?" by comparing what was sent with what was received, or with what the model expects. With noise, the honest values already differ a little, so the defender needs a **threshold**. That creates a trade-off with only two ways to be wrong.

| | Threshold too tight | Threshold too loose |
|---|---|---|
| Honest data | **False alarm.** The defender flags the system when nothing is wrong. | Correctly quiet |
| Modified data | Caught | **Missed.** Any change smaller than the threshold passes as noise. |

That gives the attacker a recipe. **Keep the change smaller than the noise, and no threshold can separate it from honest data without also raising false alarms.** What it hides depends on what the defender compares. A detector that watches tick-to-tick change can be beaten by a slow creep, because every step looks like noise. A detector that compares the client's value with the server's value sees the gap grow with the total offset, so a creep is caught once the gap clears the threshold.

Two more ways noise helps the attacker:

- **Motion flags are noisy too.** The defender has a flag for a quick position change. A jittery honest boat already triggers jumps, so the flag cannot be tuned tightly without crying wolf.
- **Statistics need data.** A defender can average many samples to shrink noise. Averaging N samples cuts random noise by roughly the square root of N, but it also delays detection by N ticks. An attacker who keeps the shift small and the time short can finish before the average catches up.

### Noise Also Affects the Controllers Themselves

- **Thermostat chatter.** Near a threshold, a noisy temperature can cross it back and forth and make the heater click on and off. Hysteresis exists to prevent this. A band narrower than the noise would not work.
- **Submarine jitter.** Noise in the position near the waypoint keeps changing the commanded heading, so the boat never rests. The 5 m deadband limits this.

## Instructor Answer Key

**Assumptions.** The boat starts parked at the waypoint (100, 100). Headings: 0 degrees is east, 90 degrees is north. The thermostat's cold limit is below its low threshold and its hot limit is above its high threshold.

| # | Prediction | Reason |
|---|---|---|
| 1 | The controller thinks the boat is 100 m west of the waypoint, so it commands 10 m/s toward the east. The true boat turns east and drives away at 10 m/s and does not stop. | The sensor lie freezes the controller's view of X, so it never sees progress. Who is fooled: the controller. |
| 2 | The controller thinks the boat is 100 m north of the waypoint, so it commands 10 m/s toward the south. The true boat drives south at 10 m/s. | Same reasoning on the Y axis. Who is fooled: the controller. |
| 3 | The boat stops dead. The controller keeps commanding 10 m/s and never finds out. | The world obeys the forged command. Turn rate is proportional to speed, so it cannot turn either. Who is fooled: the client (the world). |
| 4 | The server sees a freezing room, commands OPEN and holds it. The room heats until it reaches the hot limit. | The server never sees warmth, so it never closes. Who is fooled: the controller. |
| 5 | The server sees a scorching room, commands CLOSED and holds it. The room cools to the cold limit. | Mirror of row 4. Who is fooled: the controller. |
| 6 | The room cools to the cold limit. The server's sent command shows OPEN but the vent stays closed. | The world ignores the heat the controller asks for. Who is fooled: the client (the world). |

### Answers to the Questions

1. Server-owned (read response): speed, rudder, and the heater command. Client-owned (write request): X, Y, heading, and the room temperature.
2. About 0.1 m/s of speed per meter of distance.
3. The incoming boat (the client's true state) moves. The outgoing boat, which is what the server is told, stays at the fake position and is drawn on top.
4. Typically a few meters. Students should give their own measured number.
