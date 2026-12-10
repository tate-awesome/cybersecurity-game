# Panel: Register Table

This panel decodes the ModBus traffic into the control system's actual variables - the temperature, the heater state, the boat's heading - and lets you rewrite them. It holds two forms: **Readings** (what the traffic says) and **Modifiers** (what you want to change it to).

## What gives it data

The ModBus values decoded out of sniffed and intercepted traffic. For the values to appear, that traffic has to be reaching you - usually that means **Traffic Sniff** plus **ARP Spoof**. The Modifiers form works together with the **NFQ Hook**, which is what actually rewrites packets in flight.

## How to read it — Readings

A row per register, with:

- **Variable** - the register's name (its nickname from the register settings, or its raw `hreg_...` key).
- **Received** - the value as it arrived at your machine.
- **Sent** - the value your machine forwarded on.
- **Command** - the last ModBus command seen for it.

**Received vs. Sent is the whole point.** With no tampering they match. When the NFQ Hook is rewriting a register, *Sent* is the value you fed the controller while *Received* is the value the device really sent - the two columns show your tampering directly.

## How to read it — Modifiers

A row per modifiable register, with a **Mult** (multiplier) and **Offset** entry. The value passing through is rewritten to `value × Mult + Offset`. So a multiplier of `1` and offset of `0` change nothing; an offset of `-10` quietly subtracts ten from every reading the controller sees.

- **Save Modifiers** - saves the multiplier/offset values you typed.
- **Start / Stop (Modify)** - enables the rewriting for these registers. Nothing is altered until this is on *and* the **NFQ Hook** is running.
- **Reset Modifiers** - puts every multiplier/offset back to the no-op `1` and `0`.

A register only appears in Modifiers, and can only be rewritten, if it is marked modifiable in the register settings (see Configure Registers below).

## How to use the buttons

- **Configure Registers** - the register editor modal (see below).
- **Register Presets** - loads a ready-made register set-up for a scenario (for example HVAC or Submarine), so the right registers are shown, named, and scaled without setting each by hand.
- **Sort Forms** - reorder the Readings and Modifiers forms, or hide one.
- **Clear ModBus Data** - clears the decoded readings shown here, in the Register Graphs, and in the model view.
- The **−** (minimize) button collapses the panel.

## How to use the Configure Registers modal

It lists the registers and, for each, lets you set whether it is **shown**, its **nickname**, a **factor** and **units** (so a raw count reads as, say, degrees F), and whether it is **modifiable**. Every ModBus panel - this table, the Register Graphs, the model - follows these settings, so a nickname or a unit set here takes effect everywhere at once. **Register Presets** is the quick way to apply a whole sensible set.

## How it works

Both forms read the decoded ModBus buffer, which is filled as ModBus packets are captured and matched into request/response exchanges. Readings polls that buffer each frame and shows the latest in/out value per register. Modifiers writes your multiplier/offset into the settings the NFQ Hook consults when it rewrites a packet - so the table is where you *declare* the change and the hook is where it *happens*.

## Why it's in the app

Raw ModBus packets are register numbers and integers; this panel turns them into the system's real variables and, crucially, into a lever you can pull. Readings proves you can see the process; Modifiers proves you can steer it. Keeping them as two forms in one panel puts "what is true" right next to "what I am making the controller believe".

## Why its output is what it is

Two value columns, Received and Sent, exist so a man-in-the-middle attack is *visible as a number*, not just an effect downstream - the gap between the columns is the lie you are telling. The multiplier-and-offset shape of Modifiers is deliberate: it lets you distort a reading smoothly (a slow drift the controller trusts) rather than only slam it to a fixed value, which is both subtler and a better lesson in how dangerous small, plausible tampering can be.
