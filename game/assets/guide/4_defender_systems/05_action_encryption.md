# Action: Encryption

Scrambles the values that the client and server send each other, using a key you choose. The two devices still understand each other. Anyone listening in gets numbers that mean nothing.

## How to use it

1. Start **AP Poll** first. The command goes through it.
2. To see the difference, get an attacker's view running: start **ARP Spoof** and **Traffic Sniff**, and watch the **Sniffed** model.
3. Type a key in the **Key** field.
4. Press **Start**. The dot turns green, and the AP switches encryption on.
5. Compare the **Sniffed** model with the **Polled** one. The sniffed values stop making sense, while the polled ones carry on as before.
6. Press **Stop** to turn encryption off. This also clears the key.

## What to put in the fields

- **Key** - any word or phrase made of ordinary keyboard characters (ASCII). Accented letters and emoji are not accepted.

The field locks while encryption is on. Stop it to choose a different key. Do not use a real password: the key is sent to the AP without any protection of its own.

## How to troubleshoot

- **Button says ⚠ Input.** The key is empty. Type one first.
- **"Encryption key must be ASCII."** The key has a character outside the basic set. Use plain letters, numbers, and symbols.
- **It turns green, but the sniffed values look the same.** Check that **AP Poll** is connected, and that the sniffed model is still receiving new packets.
- **It was on, and now it is off.** The HVAC and the submarine keep separate encryption settings. If the AP changed systems, the card is showing you the other one.

## Where to read the output

- **The Sniffed model** - what an attacker sees. This is where encryption shows.
- **The Polled model, Packet Log, and Variable Graphs** - what the system is really doing. These should not change.

## How it works

The lab uses an **XOR cipher**. XOR compares two bits and gives 1 if they are different and 0 if they are the same. Its useful property is that doing it twice with the same key gets you back where you started:

- The sender works out `value XOR key` and transmits the result.
- The receiver works out `result XOR key` and has the original value again.

For example, take a speed of 25 and a key of 41:

|                              | Binary   | Decimal |
|------------------------------|----------|---------|
| Real value                   | `011001` | 25      |
| Key                          | `101001` | 41      |
| What is sent                 | `110000` | 48      |
| After XOR with the key again | `011001` | 25      |

The key you type is text, so it has to become a number first. The lab adds up the ASCII codes of its characters. `hello` is 104 + 101 + 108 + 108 + 111 = 532, which is `1000010100` in binary, and that is the key the devices use.

Because both sides use the same key, this is a **symmetric** cipher. An **asymmetric** cipher uses a pair instead: a public key that anyone may use to encrypt, and a private key that only the owner can decrypt with.

## Why it's in the app

ModBus has no encryption of its own. Anyone who can get into the path of the traffic can read every value, which is exactly what the attacker lessons do. This card shows what changes when the same traffic is protected: the attacker's position is just as good, but what they collect is worthless without the key.

## Why its output is what it is

Nothing changes on the defender's own panels, and that is the point: good encryption is invisible to the people it protects. You have to look from the attacker's side to see it working, which is why the encryption lessons put a sniffed model and a polled model on the same page.

XOR was chosen because you can work it out by hand, not because it is strong. Adding up the characters means `abc` and `cba` make the same key, and a single fixed key gives itself away to anyone who can guess one real value. Encryption also does not stop an attacker from changing or blocking a packet they cannot read. Detecting that is the job of the **Kalman Filter** and the **Flags**.
