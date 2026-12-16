# Panel: Filters

The **Filters** panel holds the sliders that tune the system's error detection: how noisy the sensors are, how noisy the filter *thinks* they are, and how big an error has to be before a flag goes up.

## What gives it data

The settings live on the AP. The sliders show the AP's current values through the **AP Poll**, and send it new ones when you move them.

## How to read it

The panel can show two forms.

**Operation Mode** - which system the AP is running, **SUBMARINE** or **HVAC**. A dash means that the AP has not answered yet.

**Submarine Settings** or **HVAC Settings** - the sliders, with each one's value at its right:

| Slider                          | System    | Range  | Default |
|---------------------------------|-----------|--------|---------|
| Sensor Noise Variance           | HVAC      | 0 - 1  | 0.10    |
| Kalman Expected Sensor Variance | HVAC      | 0 - 1  | 0.10    |
| State Error Threshold           | HVAC      | 0 - 10 | 5.0     |
| Sensor Noise Variance           | Submarine | 0 - 20 | 8.30    |
| Kalman Expected Sensor Variance | Submarine | 0 - 20 | 8.30    |
| Rudder Error Threshold          | Submarine | 0 - 10 | 2.75    |
| Speed Error Threshold           | Submarine | 0 - 10 | 2.0     |

## What each slider does

- **Sensor Noise Variance** - how much random error is added to the sensor readings. This changes the *system*: higher means messier readings.
- **Kalman Expected Sensor Variance** - how much error the filter assumes the sensors have. This changes the *filter's opinion*: higher means it trusts its own prediction more, and lower means it trusts the sensor more.
- **Error Thresholds** (State, Rudder, Speed) - how far a value may be from the filter's estimate before its flag lights up. Lower is more sensitive.

The submarine has no State Error Threshold. Its state flag works out its own limit from **Kalman Expected Sensor Variance**: the more error the filter expects, the further a reading can stray before the flag lights up.

**The first two should match.** When they do, the filter knows how much error to allow for. When the real noise is high and the expected noise is low, the filter treats ordinary noise as a real change, and flags light up with no attack at all.

## How to use the buttons

- **Reset Filters** - puts every slider for the current system back to its default. Do this between experiments, so that one does not affect the next.
- **Sort Forms** - choose which forms are shown, and drag them into order.
- The **−** (minimize) button collapses the panel to its title bar.

## Things to try

1. Set **Sensor Noise Variance** very high and **Kalman Expected Sensor Variance** very low, and watch the **Flags** panel.
2. Set the two to the same value and watch what changes.
3. Press **Reset Filters**. Raise an error threshold to its maximum, then increase the noise. Does the flag still catch anything?
4. Lower that threshold to its minimum. How often does the flag light up when nothing is wrong?

## How to troubleshoot

- **The sliders do nothing.** Check that **AP Poll** is connected.
- **Your settings were lost when you opened the workspace.** The panel sends its default values to the AP when it loads, so that every lesson starts from the same place.
- **The flags never react.** Check that the Kalman filter is on. With it off, no flag is checked.
- **A flag does not react right away.** The client and server have to pick up the new settings, and then you have to wait for the next poll. Give it a few seconds.

## How it works

Moving a slider sends the new value to the AP, which passes it on to the client and the server. The sliders then follow what the AP reports, so they always show the settings in use rather than the ones you asked for.

## Why it's in the app

Every detector has to answer the same question: how strange is too strange? There is no setting that is right for every system. A threshold that is too low cries wolf until people stop listening, and one that is too high stays quiet through a real attack. The sliders let you feel that trade-off instead of reading about it.

## Why its output is what it is

Real noise and expected noise are separate sliders because in a real system they are separate things. The noise is a fact about the hardware, and the expected value is an engineer's estimate of it. Pulling them apart shows what a bad estimate costs: a detector that is working exactly as designed and is still wrong.
