# Action: Kalman Filter

Turns the system's Kalman filter on or off. The filter predicts what the system should do next and uses that prediction to clean up noisy readings and to notice when a reading does not fit. It is on by default.

The same switch appears in two places: this card in the **Actions** panel, and **Toggle Kalman Filter** in the **Flags** panel. They control the same thing, so use whichever is on screen.

## How to use it

1. Start **AP Poll** first. The command goes through it.
2. With the filter on, set a new goal on the AP's page and watch how smoothly the system responds.
3. Turn the filter off, set another goal, and compare.
4. Turn it back on before you work with the thresholds in the **Filters** panel.

## What to put in the fields

Nothing. The settings that shape the filter are sliders in the **Filters** panel.

## How to troubleshoot

- **Turning it off makes no visible difference.** There may be too little noise to notice. Raise **Sensor Noise Variance** in the Filters panel and try again.
- **The flags stopped working.** They need the filter. While it is off, every flag stays grey, even during an attack. Turn it back on.
- **It changed when the AP changed systems.** The HVAC and the submarine each have their own filter with its own on/off setting.

## Where to read the output

- **The Polled model** - with the filter off and the noise high, the system has a harder time holding its goal.
- **Variable Graphs**, in workspaces that have them - for the submarine, **Client** is where the submarine really is, **Client (Noisy)** is what its sensor reports, and **Server** is what the controller believes. With the filter on, **Server** should follow **Client** more closely than the noisy line does.
- **Flags** - whether readings are straying from the prediction. They only work with the filter on.

## How it works

Every sensor is a little wrong, and every prediction is too. A Kalman filter combines them, and repeats the same steps for every reading:

1. **Predict.** Use the last estimate and what is known about the system to work out what should happen next.
2. **Compare.** Take the real measurement and find how far it is from the prediction.
3. **Correct.** Move the estimate toward the measurement. How far depends on the **Kalman gain**: high when the filter trusts the sensor, low when it trusts its own prediction.
4. **Update.** Adjust how certain the filter is, ready for the next reading.

The two systems use different versions:

- **HVAC - one-dimensional.** It tracks one value, the temperature, and predicts that it will stay close to the last estimate.
- **Submarine - extended.** It tracks several values that affect each other, and turning does not follow a straight-line equation. The extended filter handles that by approximating the curve with its slope at the current estimate, and working the slope out again at every step.

The server filters the state it receives, and the submarine also filters the speed and rudder commands it receives. Turning the filter off skips all of this. The control loop then acts on the raw readings, and with no prediction to compare against, the flags are switched off too.

## Why it's in the app

A physical system obeys physics, and an attacker's false readings usually do not. A room cannot drop fifty degrees in a second, and a submarine cannot jump across the map. The filter turns that common sense into a number you can check. This is **passive** detection: it watches and reports, and does not shut anything down.

## Why its output is what it is

Being able to turn the filter off shows that it does two jobs. One is security: comparing readings to a prediction. The other is control: giving the loop a steadier value to act on. Switching it off takes away both. The system has to act on every bit of noise, and nothing is left to notice a reading that does not fit.
