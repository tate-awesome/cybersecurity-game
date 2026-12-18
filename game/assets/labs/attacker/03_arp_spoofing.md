# Attacker Lab 3: ARP Spoofing

*Now that you know how to connect to the access point and pick packets out of the console, you're ready for your first real attack. By the end of this lesson, you'll be able to explain why ARP spoofing works — not just click a button and watch packets scroll by. You'll see your own computer insert itself as the man in the middle between two other devices on the network, and you'll be able to point at any packet in the console and say where it physically came from, where it's actually headed, and why your computer is the one holding it.*

## What a Packet Actually Is

Before any of this makes sense, get rid of the idea that a packet is a special network "thing." A packet is just a sequence of bytes, structured the same way a letter is: an address block at the top, a body underneath. That sequence of bytes can sit perfectly still — it's sitting on a hard drive right now, in a log file, as a .pcap you load later. It only becomes a transmission when a device **sends** it: converts those bytes into a radio signal and broadcasts it into the air for nearby devices to hear.

Every device on the WiFi network hears every broadcast — that's how radios work, there's no way to "aim" a WiFi signal at one listener. What keeps your laptop from showing you everyone else's traffic is that your network card normally throws away any frame not addressed to its own MAC address. When you turn on the sniffer, you're telling your network card to stop throwing those frames away and hand you everything it hears, addressed to you or not.

## IP vs. MAC

Every packet actually carries two separate sets of addresses, one layered inside the other, and the whole lesson hinges on keeping them straight.

- **MAC address** — burned into a device's network card. It's a physical ID, good only on your local network (your house, this classroom's AP). It never changes and it never has to be looked up for devices you're directly next to.
- **IP address** — a logical address, assigned by the network (that's why your 192.168.x.x address can change if you rejoin the AP). IP is built to work at any distance: the same addressing scheme gets a packet across the room or across the planet.

Think of it as mail. The IP address is the address written on the envelope — "123 Main St" — the thing that identifies the final destination no matter how far away it is. The MAC address is the actual mailbox the letter gets physically dropped into for the *next* leg of the trip. You hand your envelope to the mail carrier (on this network, that's the access point); the carrier doesn't care what's written on the envelope, it just looks up whose mailbox is at that address and drops the letter in. Every hop a packet makes across the internet, it gets re-addressed to a new "mailbox" (a new MAC address) for the next leg, while the IP address on the envelope — the actual destination — stays the same the whole way.

Push the metaphor one hop further. A MAC address isn't just "the neighbor's mailbox" — it's really the bin at the local post office that your letter gets sorted into next. Most of the time that bin belongs to the actual recipient's house. But if the destination is far away, the mail carrier instead drops your letter into the bin for the *next* post office down the line, which re-sorts it and drops it into a bin for the post office after that, and so on, until it finally reaches a post office local to the real address and gets delivered to an actual house. Each of those post offices is a router: every hop across the internet is one more MAC-address re-addressing, one more "which bin does this go in next," while the IP address on the envelope never changes once. That's also why ARP spoofing only works on your local network — you can only lie about who's holding which bin at your own local post office. You can't convince a post office across the country that your mailbox is suddenly theirs.

That separation is exactly what ARP spoofing abuses. **ARP (Address Resolution Protocol)** is the lookup step where a device asks the network "who has this IP address?" and gets back "that's me, here's my MAC." ARP spoofing means lying during that lookup: you tell the mail carrier (the AP, or in this case the devices directly) that *your* mailbox is the one for someone else's house number. Do that to both of two devices at once — each claiming to be the other — and every letter either of them sends gets dropped into your mailbox first, since the IP address on the envelope never changes, but the MAC address it gets routed to is a lie you planted.

## How the ARP Spoofer Actually Works

An ARP exchange only has two kinds of packets:

- **who-has** — a broadcast question: "who has IP address X?" Sent to everyone, because the asker doesn't know who to ask directly yet.
- **is-at** — the answer: "X is at this MAC address." Sent directly to whoever asked.

Under normal conditions, a device only sends an **is-at** in response to a **who-has** it actually received, for an IP address it actually owns. The spoofer breaks that rule: it sends unsolicited **is-at** packets, claiming ownership of an IP address that belongs to someone else. Devices trust these without question — ARP has no authentication built in — so the target quietly overwrites its own internal table with the lie.

To sit between two real devices, the spoofer has to lie to *both* of them at once:

- To device A, it sends: "the IP address of device B is at **my** MAC address."
- To device B, it sends: "the IP address of device A is at **my** MAC address."

Now when A tries to send something to B, it addresses the envelope to B's IP but drops it in the mailbox the lie pointed it to — your MAC. Same thing in reverse for B. Every packet either one sends now physically arrives at your network card first.

By itself that's just a denial-of-service — both devices' messages now vanish into your computer and never arrive. The second piece, **IP forwarding**, is a kernel setting that tells your machine: when a packet arrives that isn't addressed to one of your own IPs, don't drop it — look at its IP destination and send it back out toward wherever that actually is. With IP forwarding on, your computer becomes an invisible relay: it re-sends A's packet on toward B (and B's packet on toward A), so the connection between them keeps working exactly as before — except now everything passes through you first, readable, and modifiable, on the way. That's why clicking "start spoofer" also silently enables IP forwarding: without it, you've only broken their connection; with it, you've tapped it.

## Lab Steps

1. Open the app, open the **ARP Spoofing** workspace, and join the AP network.
2. In the ARP spoofing card, type address 1 into one entry and address 2 into the other — literally those words, not real IPs yet. Click **start spoofer**.
    - It'll lag for a few seconds, then packets will start appearing in the console. Pause and read a few.
    - What's the protocol? What's the op code — is it who-has or is-at? Look at pdst (the IP being asked about) and hwdst (who the question is addressed to). You're watching your computer broadcast the question "who has address 1?" and "who has address 2?" out onto the network.
    - The sniffer is off right now, so these packets are coming to the console straight from the spoofing process itself, not from something your sniffer picked up off the air. If you turned the sniffer on at this point you'd see no reply, because address 1 and address 2 aren't real IPs — nothing on the network can answer "who has that."
    - Click **stop spoofer**. It'll lag again, for the same reason it lagged on start: it's trying to look up the real MAC address that owns address 1 so it can send one last is-at correction, and that device doesn't exist.
3. If you already identified the two ICS hosts in the previous lesson, you can skip to step 4. If not, run NMAP to find the active hosts on the network. Unless other students are sharing the AP, you should see four: the router, your own computer, and the two ICS devices.
4. Type the two real target IP addresses into the ARP spoofing entries and click **start spoofer**. The status console should report "starting ARP spoof" and "ip forwarding enabled" — that second message is the piece from the section above: without it, you'd just be cutting the two devices off from each other.
    - If it reports that one or both hosts weren't found: double-check what you typed against the active hosts list, and re-run NMAP if a host may have dropped off the network.
5. Once the spoofer is running, turn the sniffer on. You'll get a flood of packets almost immediately — that's expected. You are now sitting physically between these two hosts, and every message they send each other is passing through your network card first.
6. Filter for **source: sniffing, protocol: arp, direction: out**. These are your spoofing packets — the is-at lies your computer keeps broadcasting to hold the spoof in place.
7. Filter for **source: sniffing, protocol: TCP**. Look at a few packets' MAC src/dst first: they should match your computer, on one side or the other, every time — because every one of these packets is physically touching your network card. Now look at the same packets' IP src/dst: those don't match your computer at all. They match the two target devices, back and forth. That mismatch — your MAC everywhere, but never your IP — is the signature of a MITM position: physically in the path, invisibly absent from the conversation.
8. Look for the pattern in direction: packets alternate in / out. Compare the IP src/dst of each "in" packet to the very next "out" packet — they're identical. That's because the sniffer is catching the same logical message twice: once as your network card receives it (source: device A, destination: device B), and again moments later as your computer forwards it onward (source: still device A, destination: still device B — the IP envelope never gets rewritten). Every single TCP packet between these two devices is passing through you, one hop at a time, entirely invisible to either of them.

## Check Your Understanding

### Warm-Up — Definitions

1. **REQUIRED QUESTION: In your own words, what does an ARP who-has packet mean? What does an is-at packet mean?**
2. **REQUIRED QUESTION: Which one does the spoofer send unsolicited — without ever receiving the matching question first?**
3. **REQUIRED QUESTION: What's the difference between what pdst and hwdst each describe on a who-has packet?**

### Reading a Packet

1. **REQUIRED QUESTION: Pick any TCP packet from your sniffed console. Write down its MAC src, MAC dst, IP src, and IP dst. For each of the four, say in one sentence what device it names and why.**
2. **REQUIRED QUESTION: For that same packet: is the MAC src/dst pair ever equal to your own computer's MAC address? Should it be? Why?**
3. **REQUIRED QUESTION: Is the IP src/dst pair ever equal to your own computer's IP address? Should it be? Why not?**

### Matches and Mismatches

1. **REQUIRED QUESTION: Explain, using the mailbox metaphor, why the MAC address on a packet changes at every hop, but the IP address doesn't.**
2. **REQUIRED QUESTION: You found two TCP packets, back to back, with identical IP src/dst. Their MAC addresses are different. What happened in between — walk through it packet by packet.**
3. **REQUIRED QUESTION: If you looked only at MAC addresses and never checked IP addresses, could you tell a normal packet apart from a MITM'd one? What if you only looked at IP addresses?**

### Challenge

1. **REQUIRED QUESTION: Right now you're spoofing two devices to each other. What would happen to the MAC src/dst and IP src/dst fields if you instead spoofed one of the devices to believe *the router* is you — so you could see its traffic to the whole internet, not just to the other device? Sketch what the who-has/is-at lie would need to say.**
2. **REQUIRED QUESTION: Suppose you forgot to enable IP forwarding but still sent the is-at lies to both devices. What would the two devices experience? Would your sniffer still show you their traffic? Why or why not.**
3. **REQUIRED QUESTION: A classmate claims "ARP spoofing changes the IP addresses of the two devices." Explain precisely what's wrong with that sentence, and what's actually being changed instead.**
