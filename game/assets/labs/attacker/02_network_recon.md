# Attacker Lab 2: Network Recon

*Join a tiny Wi-Fi network with no internet, listen to everything it says, and work out who is on it. That is the whole lesson, and it is the first thing a real attacker does on an unfamiliar network.*

## Overview

In this lesson you join a private access point (AP) network cut off from the wider internet. Because almost nothing is on it, every packet is easy to find and easy to understand. You will look at individual packets one at a time, which is a skill you will use in every later lesson.

Real networks are noisy: thousands of packets per second, most of them encrypted. Professionals filter and search to cope. Here the network is small and simplified on purpose, so you can see the raw patterns without the noise.

You will do two kinds of recon:

- **Passive recon (sniffing).** You only listen. Nothing you do is visible to anyone else on the network.
- **Active recon (nmap).** You send probes and see who answers. This is louder, but it finds devices that never speak on their own.

## Objectives

By the end of this lesson you will be able to:

1. Join the private AP network and confirm you are on the right one.
2. Capture a snapshot of what happens when a device joins a network.
3. Read a single packet in the packet console: its source, destination, protocol and purpose.
4. Explain what ARP "who-has" and "is-at" messages are and why they are broadcast.
5. Use nmap to discover hosts, and say what it found that the sniffer did not (and the reverse).
6. Build a table that maps every device on the network to its MAC address and IP address.

## What You Need

- The ICS Security Lesson App, installed on your computer.
- Your device (the kit that broadcasts the private AP). You need its name, which is printed on it. The example in this lesson uses ap-config.
- The name of your normal home or campus Wi-Fi network, so the app can switch you back afterward.
- Something to write with: you will fill in a table of addresses at the end.

## Background: How Devices Talk

Devices from different companies, running different operating systems, can talk because they all follow the same rules, called **protocols**. A protocol says how a message is formatted, addressed, sent, received, checked for errors, and ended. Think of mailing a letter: everyone agrees where the address goes, where the stamp goes, and what language the letter is in, so any post office can deliver it.

A single action usually uses many protocols at once. Opening a website, for example, involves one protocol to look up the site's IP address, another to open a reliable connection, another to encrypt it, and another to format the page. On this small network you will see the first, simplest layers of that stack up close.

### Who Is on a Network

| Device | What it does | Looks at |
|---|---|---|
| Client | Asks for information or services (laptop, phone, browser) | n/a |
| Server | Answers requests (websites, files, logins) | n/a |
| Switch | Connects devices on one local network and forwards data only to the intended device | MAC addresses |
| Router | Connects different networks together and picks the next hop | IP addresses |
| Wireless access point (AP) | Lets wireless devices join a network over radio instead of cables | Radio signal |

A home "Wi-Fi router" is usually all of these in one box. Your device does the same job on a very small scale: it is the AP and the router for the private network, but it has no connection to the internet behind it. That is intentional. It keeps the real internet safe from students running hacking tools, and it makes the network small enough to understand completely.

### Two Kinds of Address

Every device on this network has two addresses, and you will need to tell them apart.

- **MAC address.** A hardware identifier built into the network adapter, written as six pairs of hex digits, like aa:bb:cc:11:22:33. It works only on the local network. Switches and access points use it to deliver a frame to the right device.
- **IP address.** A logical address assigned when you join the network, written like 192.168.8.231. Routers use it to move packets between networks.

When a packet is built, the sender knows the destination's IP address but needs its MAC address to hand the frame over. Looking that up is the job of ARP.

### ARP: Asking Who Owns an IP Address

The Address Resolution Protocol (ARP) maps an IP address to a MAC address. It works as a shouted question and a quiet answer:

- **who-has** (request): "Who has IP 192.168.8.1? Tell 192.168.8.231." This is sent to every device at once.
- **is-at** (reply): "192.168.8.1 is at aa:bb:cc:11:22:33." This is sent only to the device that asked.

The "to everyone" destination is the **broadcast address**, ff:ff:ff:ff:ff:ff. Every device on the local network receives and examines a broadcast frame. That is why a passive listener, which cannot read other people's private conversations, still sees every ARP request. Broadcast messages are addressed to all of us.

## Your Tools

Three parts of the app do the work in this lesson. Learn what each one can and cannot tell you, because recon is mostly about choosing the right tool for the question.

| Tool | Style | How it works | What it can see | What it misses |
|---|---|---|---|---|
| Sniffer | Passive (silent) | Your computer's network adapter copies every frame it receives and passes it to the app | Broadcast traffic, traffic addressed to you, and anything a device announces on its own | Devices that stay quiet; other devices' private conversations |
| nmap | Active (noisy) | Sends probe packets to addresses on the network and records who answers | Every device that answers, plus open ports and a guess at the device type | Devices that ignore probes, and anything that changes after the scan |
| Packet console | Display | Lists each captured packet as one line; click a line to inspect it | Whatever the sniffer and nmap produce | Nothing by itself: it only shows what other tools collect |

### How a Sniffer Works

A packet is a sequence of bits (ones and zeros) sent through the air as radio waves. On a given channel, only one device can transmit at a time, so devices take turns "shouting" their sequences of bits. Every device in range hears every sequence and translates it back into a complete packet.

Your computer is always listening this way. By default, it checks each packet's destination MAC address, keeps the ones addressed to it (and broadcasts), and forgets the rest immediately. Some tools can force your adapter to keep packets that were meant for other devices. This is often called **promiscuous mode** or **monitor mode**.

A **sniffer** is software that collects the packets your computer is hearing and delivers them to a human-readable display. Many sniffers go further: they filter, sort, and group packets into conversations, so you can see which packets are a request and its reply instead of a pile of separate lines.

One limit to remember: on a password-protected Wi-Fi network, other devices' private traffic is encrypted. Even when your adapter keeps those packets, you can usually see who sent them and how big they are, but not what they say.

### Reading a Console Line

Every line in the packet console is one packet. As you work, look for these columns (names may differ slightly in your version of the app):

- **Time:** when the packet was seen.
- **Source / Destination:** who sent it and who it was addressed to. These can be MAC addresses, IP addresses, or both.
- **Protocol:** what kind of message it is, such as ARP, DHCP, DNS, ICMP or TCP.
- **Info:** a one-line summary, such as "Who has 192.168.8.1? Tell 192.168.8.231".

Colors show which tool produced the line. Sniffed packets are green, and packets produced by an ARP scan are yellow.

### Pausing the Console

Packets arrive faster than you can read them. The **pause** control freezes the display so you can study a packet. The sniffer keeps listening while paused, and new packets appear when you resume. Most of this lesson is spent paused.

**Ethics.** Sniffing and scanning are legal and safe on a network you own or have permission to test. Doing the same on someone else's network without permission can break the law and school policy. This lesson's private network exists so that you have a safe place to practice.

## Part 1: Join the Private Network

**Goal:** get your computer onto your device's private AP network, and confirm it worked.

1. Open the app.
2. Open the **Network Recon** workspace.
3. Find the **Wi-Fi connection** card. It has two entries:
    - **Home network:** the Wi-Fi you normally use (for example, your campus or home network).
    - **Device name:** the name of your device's private AP. It is printed on your device. In this lesson's examples it is ap-config.
4. Check both entries. If you are already connected to your device's AP when you open the app, the app may not realize it and may show the device as your home network. Correct the entries by hand so that each one holds the right name.
5. Click **Connect to device**. The connection can take up to 10 seconds.
6. Look at the footer at the bottom of the app. It reports which Wi-Fi network you are on and which of the two roles it plays.

| Footer says | Meaning | What to do |
|---|---|---|
| Wi-Fi: ap-config - device | You are on the private AP. | Continue to Part 2. |
| Wi-Fi: ap-config - home | The app believes your device is your home network. | The entries are swapped or wrong. Fix them and reconnect. |
| Wi-Fi: eduroam - device | You are on the campus network, not the private AP. | The connection did not take. Wait 10 seconds, then try again. |

The app saves these names for the whole app, so you only need to enter them once per computer.

### What Just Happened

Your computer disconnected from your normal Wi-Fi and joined your device's access point. This private network is **isolated**: it has no path to the internet. Only the devices within radio range of your AP can talk to each other, which is typically your computer, the device itself, and a few other small devices. Because your computer cannot reach the internet from here, apps that expect one will fail. You will see this failure later, and it is useful evidence.

**Checkpoint.** Do not continue until the footer shows your device name in the *device* role.

## Part 2: Capture a Join

**Goal:** record the conversation your computer has when it joins a network, then study it later at your own pace.

When a device joins, it knows nothing: not its own IP address, not the router's address, not who else is there. It has to ask. That conversation happens in the first second or two, so you have to be listening before it starts.

1. Disconnect from the private network (use the app's disconnect control, or your computer's Wi-Fi menu).
2. Turn the **sniffer on**.
3. Reconnect with **Connect to device** and wait for the footer to confirm the connection.
4. Turn the **sniffer off**.

You now have a snapshot of one join, saved in the packet console. Do not clear it. You will inspect it in Part 3.

### What a Join Looks Like

The exact packets depend on your computer and adapter, but a join usually follows this order:

| Step | Protocol | Plain-language meaning | Typical addressing |
|---|---|---|---|
| 1 | Wi-Fi authentication | "I know the password; let me in." The AP and your computer prove it to each other. | Radio level, often hidden by your operating system |
| 2 | DHCP **Discover** | "Is there a DHCP server? I need an IP address." | From 0.0.0.0 to 255.255.255.255, broadcast |
| 3 | DHCP **Offer** | "You can have 192.168.8.x." | From the router to you |
| 4 | DHCP **Request** | "Yes, I'll take that one." | Still broadcast, so other DHCP servers can hear |
| 5 | DHCP **ACK** | "Confirmed. It is yours for a set time." | From the router to you |
| 6 | ARP | "Is anyone else already using this address?" and "Who has the router's IP?" | Broadcast ff:ff:ff:ff:ff:ff |
| 7 | Background chatter | Your computer announces itself: name lookups, service discovery, multicast group joins | Broadcast or multicast |

**Do not worry if step 1 is missing.** The Wi-Fi password exchange happens below the level your computer normally shows to software, so many sniffers never see it. Steps 2 to 7 should be there.

### Why DHCP Starts from Nothing

DHCP is the protocol that hands out IP addresses. Your computer has no address yet, so it sends its first message from 0.0.0.0 to 255.255.255.255, which means "this computer, no address yet" to "everyone." That is the only way to ask a question when you do not know anyone's address. Anyone on the network can hear it. This is one reason an attacker joining a network learns a lot immediately: the router announces itself in the Offer, and the address range it hands out shows how the network is laid out.

## Part 3: Watch the Network and Inspect Packets

**Goal:** see what a quiet network sounds like, and learn to read one packet at a time.

1. Make sure you are still on the private network (check the footer).
2. Turn the **sniffer on** and watch the packet console for a minute or two.
3. Leave your browser or other apps open in the background. They will make traffic you can see.

You should see at least the access point and two other devices on the network. You will not see everything they say. The sniffer shows you broadcast messages and messages addressed to your computer. Private conversations between other devices are addressed only to each other, and your adapter does not receive them.

### What You Will Probably See

| You see | Protocol | What it means |
|---|---|---|
| "Who has 192.168.8.x? Tell 192.168.8.y" | ARP who-has | A device asking the whole network for another device's MAC address |
| "192.168.8.x is at aa:bb:..." | ARP is-at | The answer to an ARP question |
| Messages to 224.0.0.251 or 239.255.255.250 | mDNS, SSDP | Devices announcing themselves and their services to a group of listeners |
| Messages with type "destination unreachable" | ICMP | A reply meaning "I cannot deliver that" |
| Messages from your own computer to outside addresses | DNS, TCP, QUIC | Your apps trying to reach the internet |

The unreachable messages tell a story. Your browser, your operating system and your apps constantly try to reach the internet, for updates, time, and connectivity checks. This network has no internet, so the router has nowhere to send those packets. It answers each one with an ICMP "destination unreachable" error. You are watching the network fail to do something, which is a good way to learn what it is trying to do.

### Inspect One Packet

Pause the console, then click one packet. Pick an ARP line first. Answer these about it:

- **Source MAC and destination MAC.** Is the destination ff:ff:ff:ff:ff:ff? If so, it is a broadcast.
- **Source IP and destination IP.** Whose are they? ARP packets carry the IPs inside the message itself.
- **Operation.** Is it a request (who-has) or a reply (is-at)?
- **Which tool saw it.** Check the line's color.

Then pick a different protocol, such as ICMP or mDNS, and compare. Notice that every packet is a stack of layers, each with its own addresses: the MAC addresses belong to the local network layer, the IP addresses belong to the layer above it, and the protocol-specific message sits on top. In later lessons you will edit these layers, so get comfortable seeing them now.

### Collect the Addresses

With the console still paused, look at the **last 20 packets**. Write down every **unique IP address** you see, both as a source and as a destination. Ignore duplicates. Keep this list for Part 4.

## Part 4: Scan with nmap

**Goal:** actively find every device, including the quiet ones, and compare the result with what you heard.

1. Turn the **sniffer on**.
2. Click the **nmap** button.
3. Watch the packet console. You should see your device send packets to a long run of IP addresses, one after another, in order.
4. Wait about 10 seconds. The discovered hosts appear in the results.
5. Turn the sniffer off, then compare the nmap results with your list of IP addresses from Part 3.

### How nmap Works

What you just watched in the console is what an nmap scan is: a ping to every possible IP address within a range. Your device counts through the addresses one at a time, asking each "are you there?" A device that is present and awake answers, and nmap records it. Sniffing waits for devices to speak; nmap does not wait, which is why it finds quiet devices that the sniffer never heard.

For each host that answers, nmap also tries to learn more:

- **MAC address:** taken from the reply, and the first half of it identifies the hardware manufacturer.
- **Open ports:** doors a device is listening on. For example, 22 is SSH, 53 is DNS, 80 is HTTP and 443 is HTTPS. On the industrial side of this course, 502 is Modbus.
- **Filtered ports:** ports that did not answer at all, which usually means a firewall or a device built to stay silent.

In a past scan of the course testbed, nmap reported a router with ports 22, 53, 80 and 443 open, and a couple of small ESP32 devices with every port filtered. Your results may differ in addresses and devices, but the pattern should look similar: the router offers many services, and tiny embedded devices offer almost nothing.

### Questions to Answer

1. **REQUIRED QUESTION: Did nmap find any device that you did not see in the sniffer? Why do you think it was quiet?**
2. **REQUIRED QUESTION: Did the sniffer see any address that nmap did not? What might explain that?**
3. **REQUIRED QUESTION: Which device has the most open ports? What does that suggest about its job?**
4. **REQUIRED QUESTION: What details did nmap work out that the sniffer cannot know, such as the manufacturer?**

**Think like an attacker.** Sniffing leaves no trace, but a scan creates a burst of packets that anyone watching could notice. A careful attacker listens first and scans only when they need to. A careful defender watches for scans.

## Part 5: Map the Network

**Goal:** combine everything you learned into one table of who is on the network.

Open the packet console, nmap results and your notes from Part 3. Fill in one row per device. Add rows as needed.

| Device | IP address | MAC address | Seen by sniffer? | Found by nmap? | Notes |
|---|---|---|---|---|---|
| My computer | | | | | |
| Router / AP | | | | | |
| Device 3 | | | | | |
| Device 4 | | | | | |

### Questions

1. **REQUIRED QUESTION: What is your computer's IP address? What is its MAC address?**
2. **REQUIRED QUESTION: What is the router's IP address? What is its MAC address? How can you tell which device is the router?**
3. **REQUIRED QUESTION: How many other devices are on the network, and what are their addresses?**
4. **REQUIRED QUESTION: What is ff:ff:ff:ff:ff:ff? Why does it appear as a destination but never as a source?**
5. **REQUIRED QUESTION: Did you see any unusual MAC addresses? Look at the first pair of hex digits: some addresses are randomized by phones and laptops for privacy, which can make a device look "weird" even though it is normal. Which of your MAC addresses might be randomized?**
6. **REQUIRED QUESTION: Pick one ARP who-has packet and its is-at reply. Write both out in plain English, including who asked and who answered.**
7. **REQUIRED QUESTION: A device joins the network. List, in order, the first four messages you expect to see and why each is needed.**

### Stretch

- Run the join capture from Part 2 again. Which packets are the same as last time, and which differ? What does that tell you about which values are fixed (a MAC address) and which are assigned (an IP address)?
- Pick the device with the fewest open ports. Based on what you know about it, why might it be built that way?

## Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| Footer never shows the device name | Wrong device name, or the device is out of range or off | Check the name against your device, move closer, and try again |
| Footer shows the home network in the *device* role | The app does not know you were already connected | Correct both entries by hand and reconnect |
| The sniffer shows nothing | Not on the private network, or the sniffer is off | Check the footer, then toggle the sniffer |
| Only a few packets, no ARP | The network is quiet | Wait a minute, or reconnect with the sniffer on to create traffic |
| nmap finds only the router | The other devices are asleep or filtering probes | Rerun after waking them, and compare with the sniffer |
| Your computer has no internet | Expected. The private network has none. | Reconnect to your home network with the app when you are done |

## What You Learned

- A device that joins a network starts knowing nothing and learns everything by asking questions, mostly by broadcast.
- **Sniffing is passive.** It is silent, but it only hears what is addressed to everyone or to you.
- **Scanning is active.** It finds quiet devices, but it is noisy.
- Every packet is a stack of layers with addresses at each: MAC addresses for the local hop, IP addresses for the end-to-end path.
- ARP translates an IP address into a MAC address, and it trusts whatever answers.

## Why This Matters

Real attackers do exactly this when they first reach a network: listen, then map. Everything on the real internet is louder and encrypted, but the questions are the same: who is here, what are their addresses, and what do they say to one another.

Notice the last bullet above. ARP accepts an answer from anyone, with no proof. In the next lessons you will use that trust to put your computer between two devices and watch, and then change, what passes through.

When you are finished, use the app to reconnect to your home network.
