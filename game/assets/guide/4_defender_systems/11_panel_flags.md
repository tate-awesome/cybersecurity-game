# Panel: Flags

The **Flags** panel is the alarm board. Each flag watches one kind of error and lights up red when a value strays too far from what the system expected.

## What gives it data

The client and the server do the checking, and report the results to the AP. The **AP Poll** brings them back. The app only displays them, so the flags work the same way whether or not anyone is watching.

## How to read it

Each flag is a dot and a label. **Grey** means within limits. **Red** means the threshold has been passed.

Grey can also mean that nothing is being checked. Every flag is off while the Kalman filter is off, and the submarine's flags are off while the **AP Tunnel** is on.

**HVAC ERROR DETECTION FLAG:**

- **State Filtering Threshold Surpassed** - the temperature the server received is too far from the filter's estimate.

**SUBMARINE ERROR DETECTION FLAGS:**

- **State Filtering Threshold Surpassed** - the reported position or heading is too far from the filter's prediction. The **server** raises this one, because it is the server that receives the state. It has no threshold slider: its limit comes from how much error the filter expects.
- **Speed Filtering Threshold Surpassed** - the speed command received is too far from the filter's estimate.
- **Rudder Filtering Threshold Surpassed** - the rudder command received is too far from the filter's estimate. The **client** raises both of these, because it is the client that receives the commands.

So *which* flag lights up is a clue to *where* the problem is. The state flag points at data going to the controller. The speed and rudder flags point at commands coming back.

**KALMAN FILTER** - whether the filter is on or off.

## How to use the buttons

- **Toggle Kalman Filter** - turns the filter on or off for the current system. See **Action: Kalman Filter**.
- **Sort Forms** - choose which forms are shown, and drag them into order.
- The **−** (minimize) button collapses the panel to its title bar.

How sensitive the flags are is set in the **Filters** panel, not here.

## What a red flag means

A flag says that something does not fit. It does not say why. There are three usual reasons:

- **An attack.** Someone is changing values in transit. The flag lights up when the false values first appear, and again whenever they jump. If they then hold steady, the filter gets used to them and the flag can go out with the attack still running.
- **Noise.** The sensors are noisier than the filter expects. The flag tends to flicker.
- **A bad setting.** A threshold is so low that ordinary readings pass it.

To tell them apart, press **Reset Filters** and watch again. If the flag goes away, the settings were the problem. Either way, check the readings themselves: compare **CLIENT** and **SERVER** in the **Packet Log** for the submarine, or look for a temperature that does not match what the heater is doing. Do not take a flag going out as proof that the attack is over.

## How to troubleshoot

- **Every flag stays grey during an attack.** Check that the Kalman filter is on and the AP Tunnel is off. The flag may also have lit up and gone out between two polls, or the change may be too small to pass the threshold. Lower the threshold in the Filters panel, then change the attack's values and watch again.
- **A flag is always red.** Press **Reset Filters**. If that does not clear it, check whether an attack is still running from an earlier step.
- **The flags never change at all.** Check that **AP Poll** is connected.

## How it works

For every reading, the filter makes a prediction and measures how far off it was. If the difference is bigger than the limit, the device marks that reading as an anomaly. The panel shows the result from the newest reading, so a flag clears by itself once readings are back within limits. A brief spike between two polls can come and go without your seeing it.

## Why it's in the app

Encryption hides data, but it cannot tell you that data was changed. The flags can, because they check readings against the physics of the system instead of trusting the messenger. This is how the defender finds out about an attack. The **AP Tunnel** is what you do about it.

## Why its output is what it is

The panel uses plain on/off dots because an alarm has to be understood at a glance, and the details are one panel away. The flags do not stop the system or change a command. That is deliberate: a false alarm that shut off the heat or stopped the submarine could do as much harm as an attack, so the decision stays with the person watching.
