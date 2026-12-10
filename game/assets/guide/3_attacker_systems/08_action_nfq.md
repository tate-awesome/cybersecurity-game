# Action: NFQ Hook

The NFQ (Net Filter Queue) Hook catches each packet passing through your machine *before* it is forwarded, so the app can rewrite it in flight. This is the tool that turns a man-in-the-middle from a watcher into a tamperer.

## How to use it

1. Get traffic flowing through your machine first (see **ARP Spoof**) - the hook can only touch packets that pass through you.
2. Decide what you want to change, in the **Modifiers** form of the **Register Table** panel (set a multiplier/offset on a register and enable it). See the Register Table page.
3. Press **Start NFQ**. The dot goes yellow while it sets up the packet queue, then green once it is really intercepting.
4. Press **Stop NFQ** to stop rewriting and release the queue.

## What to put in the fields

The NFQ card itself has no fields - *what* it rewrites is set in the **Modifiers** form, not here. The card only turns the rewriting machinery on and off.

## How to troubleshoot

- **Dot stuck yellow / "did not stop in time".** The hook sets up system firewall rules and a packet queue; if the worker cannot finish (or cannot tear down), it leaves the card honest about it rather than claiming a clean state. On Linux those are iptables rules - if a stop warns, the rules may still be live and a retry is in order.
- **Values aren't changing.** The hook only rewrites what the **Modifiers** form says to, and only while a modifier is enabled. Check a modifier is set *and* enabled, and that the relevant register is marked modifiable in the register settings.
- **Nothing to intercept.** The hook needs packets passing through you - confirm ARP Spoof is green and traffic is actually flowing.

## Where to read the output

- **Packets** - intercepted packets carry the *NFQ Hook* observer. The packet filter's **Interceptor Side** field lets you see a packet **Before Rewrite** (as it arrived) and **After Rewrite** (as it left), so you can confirm your change landed.
- **Register Table** - the *Received* vs *Sent* columns show the value coming in versus the value you forwarded, side by side.
- **The Sniffed System Model / Register Graphs** - show the forwarded ("out") values, so tampering appears as a gap between what the device sent and what the controller was told.

## How it works

The hook sits on the forwarding path your machine already has (from ARP Spoof). Each packet is handed to the app before it continues; if it is a ModBus packet naming a register you have set a modifier on, the app alters the value and lets the changed packet continue on its way. Both the original and the rewritten form are recorded, which is what the *Before/After Rewrite* filter and the *Received/Sent* columns read from.

## Why it's in the app

Reading traffic proves confidentiality is broken; changing it proves *integrity* is. The NFQ Hook is how the lab demonstrates the most dangerous cyber-physical attack - not stealing readings but feeding the controller false ones, so it acts on a world that is not real. Splitting "turn interception on" (this card) from "decide what to change" (the Modifiers form) keeps each step clear.

## Why its output is what it is

The hook keeps both the before and after of every packet because the whole lesson is the *difference* between them - what the device sent versus what you made the controller see. The yellow setup phase and the blunt "did not stop in time" warning are deliberate: this action installs real firewall rules, so it tells you the truth about whether they are up, rather than pretending a flip of the button is instant or clean.
