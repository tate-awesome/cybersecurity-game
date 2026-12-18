# Attacker Lab 1: Internet Traffic

**Time:** about 20 minutes. **Skill needed:** none. If you can watch a video, you can do this lab.

## The Big Idea

Everything you do online is made of **packets**.

A video, a game, a photo, a text message: none of them travels as one big piece. Your device chops everything into tiny chunks called packets, sends them one at a time, and the other side puts them back together. A single YouTube video is hundreds of thousands of packets. Loading one web page is often a few hundred.

A packet is just **data in an envelope**. The envelope says who it's from and who it's going to. The inside is a small piece of whatever you were doing. That's all. There is no magic, and nothing in there is "special". When you finish this lab, the internet should feel less like a cloud and more like a really fast mail room.

## How the Tools Work (Read This First, It's Short)

**The sniffer** is a listener. It watches your computer's network connection and writes down every packet that goes by, like a person standing at a mailbox who notes down every envelope (not opening anything, just noting it).

**The Packet Console** is the list of notes. Every line is ONE packet. Each line tells you roughly:

- **Time**: when the packet went by
- **Source**: who sent it
- **Destination**: who it was going to
- **Protocol**: what "language" or style of envelope it uses (more on this below)
- **Length**: how big the packet was, in bytes

**The Packets per Second chart** is the heartbeat monitor. Every second, it counts how many lines showed up in the console and plots that number. Tall = lots of packets that second. Flat near zero = nearly silent.

The chart and the console are the same thing, seen two ways. The console shows you the individual packets. The chart shows you how fast they're arriving.

## Meet One Packet

Before we go hunting, here is what a single packet looks like. This is a real *kind* of packet you'll catch later: your computer asking, "What is the address of youtube.com?" (The exact numbers are made up for this example, but the structure is exactly what you'll see.)

It is **71 bytes** long. We'll look at it three ways: the way a computer sees it, the way a hacking tool shows it, and the way a human would say it.

### View 1: Raw Hex (What the Computer Sees)

Each pair of characters is one byte. This is the whole packet, and nothing else is hiding:

```
94 83 c4 0a 1b 2c 3c 22 fb 12 34 56 08 00 45 00
00 39 4f 2a 40 00 40 11 59 51 c0 a8 08 e7 c0 a8
08 01 d4 31 00 35 00 25 bb 3e 1a 2b 01 00 00 01
00 00 00 00 00 00 07 79 6f 75 74 75 62 65 03 63
6f 6d 00 00 01 00 01
```

That wall of numbers is all a packet is. Everything else in this lab is just a nicer way to read it.

### View 2: Scapy-Style .show() (What a Hacking Tool Shows)

Scapy is a popular Python tool for building and reading packets. This is how it would unpack the same bytes into labeled pieces:

```
###[ Ethernet ]###
  dst       = 94:83:c4:0a:1b:2c
  src       = 3c:22:fb:12:34:56
  type      = IPv4
###[ IP ]###
     version   = 4
     ihl       = 5
     tos       = 0x0
     len       = 57
     id        = 20266
     flags     = DF
     frag      = 0
     ttl       = 64
     proto     = udp
     chksum    = 0x5951
     src       = 192.168.8.231
     dst       = 192.168.8.1
###[ UDP ]###
        sport     = 54321
        dport     = domain
        len       = 37
        chksum    = 0xbb3e
###[ DNS ]###
           id        = 6699
           qr        = 0
           opcode    = QUERY
           rd        = 1
           qdcount   = 1
           ancount   = 0
           nscount   = 0
           arcount   = 0
           \qd        \
            |###[ DNS Question Record ]###
            |  qname     = b'youtube.com.'
            |  qtype     = A
            |  qclass    = IN
```

Notice the pieces are **stacked like envelopes inside envelopes**: Ethernet on the outside, then IP, then UDP, then DNS in the middle.

### View 3: Plain English (What It Means)

"Hi, router. It's me, the laptop at 192.168.8.231. Here's question number 6699: **what is the address of youtube.com?** Please send the answer back to my port 54321."

### The Packet, Piece by Piece

| Layer | Bytes (hex) | What it is | In plain English |
|---|---|---|---|
| **Ethernet** (14 bytes) | 94 83 c4 0a 1b 2c | Destination MAC | The street address of the next stop: your router |
| | 3c 22 fb 12 34 56 | Source MAC | The street address of your laptop |
| | 08 00 | Type | "The next envelope is IPv4" |
| **IP** (20 bytes) | 45 00 | Version and header size | "This is IPv4, and this envelope header is 20 bytes" |
| | 00 39 | Total length | "This envelope plus everything inside is 57 bytes" |
| | 4f 2a 40 00 | ID and flags | Bookkeeping for if the packet needs to be split up |
| | 40 | Time to live (64) | "Give up on me after 64 hops, so I don't wander forever" |
| | 11 | Protocol (17) | "The next envelope is UDP" |
| | 59 51 | Checksum | A tiny self-check that catches damage in transit |
| | c0 a8 08 e7 | Source IP | **192.168.8.231**, who it's from |
| | c0 a8 08 01 | Destination IP | **192.168.8.1**, who it's going to |
| **UDP** (8 bytes) | d4 31 | Source port (54321) | The "apartment number" on your laptop that asked |
| | 00 35 | Destination port (53) | "Deliver this to the DNS phone book service" |
| | 00 25 | Length | "This UDP piece is 37 bytes" |
| | bb 3e | Checksum | Another self-check |
| **DNS** (29 bytes) | 1a 2b | Question ID (6699) | A number so the answer can say which question it answers |
| | 01 00 | Flags | "Please look this up for me" |
| | 00 01 00 00 00 00 00 00 | Counts | "I'm asking 1 question; I'm not answering anything" |
| | 07 79 6f 75 74 75 62 65 | 7 + "youtube" | The word **youtube**, with its length in front |
| | 03 63 6f 6d 00 | 3 + "com" + end | The word **com**, then a zero meaning "done" |
| | 00 01 | Type A | "I want an IPv4 address" |
| | 00 01 | Class IN | "On the regular internet" |

### Try This

- Look at the raw hex again. Can you spot the letters y-o-u-t-u-b-e? (The bytes 79 6f 75 74 75 62 65 are those letters, using the standard code where 79 means "y".) **This packet is not encrypted**, so anyone listening can read which site you asked about. Hold onto that thought.
- Find your own IP address in the table. Packets always carry a "from" and a "to".
- Notice that the actual *question* is only 29 of the 71 bytes. The rest is envelopes.

## Setup

1. Open the app.
2. Open the **"Internet Traffic"** workspace under **"Attacker Lessons"**.
3. Find the **Packets per Second** chart and the **Packet Console**. Keep both visible.
4. Close extra tabs, streaming apps, and downloads on your computer if you can. A quiet computer gives a cleaner chart.
5. Press **Start** on the sniffer.

You should see lines appear in the console and the chart start to move. If nothing happens, check that you picked the right network connection, or ask your instructor.

## Part 1: Listen to Silence

Do nothing for 30 seconds. Don't touch the mouse. Just watch.

**Predict first:** Will the chart be completely flat at zero?

Look at the chart and console.

- Is it truly zero? (Probably not.)
- Click on a few packets. Who are they from and to?

**What's going on:** Your computer is never fully quiet. Even when you do nothing, it's checking for updates, syncing apps, and asking the network "who else is here?". Little background chatter like this is normal. **This is your baseline.** Write down roughly how many packets per second you see.

**Checkpoint:** I can point at the baseline on the chart. ☐

## Part 2: Load a Web Page

1. Open a browser and go to a simple page (a news site or Wikipedia article works well).
2. Watch the chart the moment you press Enter.

You should see a **burst**: a spike that rises quickly, then falls back toward the baseline.

### Questions

1. **REQUIRED QUESTION: How tall was the spike compared to your baseline?**
2. **REQUIRED QUESTION: How many seconds did it last?**
3. **REQUIRED QUESTION: Scroll the console back to the moment of the spike. About how many packets were there? (Estimate. Hundreds is normal.)**

**What's going on:** Your single click turned into hundreds of packets: some asking "where is this website?", some saying "hello, let's start talking", and many carrying the page's text and pictures back to you in small pieces. When the page finished loading, the packets stopped. **Your click felt like one thing. The network saw hundreds.**

**Checkpoint:** I can see that one action = many packets. ☐

## Part 3: Watch a YouTube Video

Open YouTube and pick any video. Keep the chart in view.

### 3A: Let It Play Normally

Press play and watch the chart for about 60 seconds without touching anything.

- Right at the start, expect a big burst. The player is quickly filling up a "buffer" (it downloads ahead so playback doesn't stutter).
- After that, expect **bursts with quiet gaps** between them, or a steady medium level. The player only fetches more video when its buffer runs low.

### 3B: Skip Around Quickly

Now click different spots on the video's timeline, five or six times fast.

**Predict first:** Will traffic go up, go down, or stay the same?

You should see **more spikes**. Each time you jump to a part of the video you haven't downloaded yet, the player has to ask for fresh data, and a new burst of packets arrives.

### 3C: Hit the Back Arrow a Couple of Times

Now go back a few seconds a few times (use the left arrow key or the back arrow button).

**Predict first:** Will traffic go up?

You should see **little or no increase**. Why?

**What's going on:** The video you just watched is already sitting on your computer, in the buffer. Going backward just replays data you already have. Nothing new needs to travel across the internet. **If there's no new data to fetch, there are no new packets.** Skipping forward to somewhere unplayed is different: you need data you don't have yet, so packets come.

Your chart is basically a window into whether your device is *asking for something new*.

**Checkpoint:** I can explain why skipping forward makes spikes but going back barely does. ☐

## Part 4: Play a .io Game

Open any .io game in your browser (agar.io, slither.io, or similar) and play for about a minute.

Watch the chart and console.

**Compare it to the video.** A video made big bursts. A game is different. Expect:

- A steady, constant stream of packets, rarely calm
- Packets that are **small** (check the Length column)
- Lots of them, because the game keeps asking "where is everyone?" and telling the server "here is where I moved", many times per second

**What's going on:** A video needs a lot of data, but it can prepare it ahead of time. A game can't: everyone's position changes constantly, and the server must stay up to date. So it sends tiny updates, constantly.

Now **leave the game** (close the tab). Watch the chart.

- How fast did the traffic drop?
- Does it return to your baseline from Part 1?

**Checkpoint:** I can tell what a video's chart looks like and what a game's chart looks like. ☐

## Part 5: Read the Packets

Look at the **Protocol** column in the Packet Console. Scroll through everything you captured.

Protocols are just the different "styles of envelope". You'll probably see some of these:

| You might see | In plain English |
|---|---|
| **DNS** | A phone book lookup: "what's the address of youtube.com?" |
| **TCP** | Careful delivery: both sides confirm each packet arrived |
| **UDP / QUIC** | Fast delivery with fewer confirmations; very common for video and games |
| **TLS** | Scrambled (encrypted) data, so listeners can't read the contents |
| **ARP** | Local network question: "who here has this address?" |
| **HTTP** | Plain web traffic (rarer these days, because most sites encrypt) |

You may see others. If you do, jot them down; it's fine not to know them yet.

### Questions

1. **REQUIRED QUESTION: Which protocol shows up the most?**
2. **REQUIRED QUESTION: Click a video packet and a game packet. Which is bigger?**
3. **REQUIRED QUESTION: Can you read the *contents* of the packets you looked at? Why or why not? (Hint: look at the TLS row above.)**
4. **REQUIRED QUESTION: Find a DNS packet in your console and click it. Can you find the website name inside it, like the "youtube" in our example packet? Compare it to "Meet One Packet" at the top of this lab.**

## Wrap-Up

You should be able to answer these in your own words:

1. **REQUIRED QUESTION: What is a packet?**
2. **REQUIRED QUESTION: What does one line in the Packet Console represent?**
3. **REQUIRED QUESTION: What does the Packets per Second chart measure?**
4. **REQUIRED QUESTION: Why does one click make hundreds of packets?**
5. **REQUIRED QUESTION: Why does going backward in a video barely change the chart?**
6. **REQUIRED QUESTION: Why is game traffic steady and small, while video traffic comes in big bursts?**

### The One Sentence to Remember

**Your connection to the internet is not one thing. It's hundreds of little packets per second, and every one of them is just data in an envelope.**

## Why This Matters for Hacking

You just did the first thing a real attacker does: **listen**. You didn't break anything and you didn't need any special access to your own traffic. You just watched.

Everything later in this course builds on what you saw today:

- If everything is packets, then **packets can be watched** (sniffing).
- If packets are just data, then **packets can be changed** (modifying).
- If packets carry envelopes with addresses, **addresses can be faked** (spoofing).

Keep the mental picture of a flood of tiny envelopes. It will carry you through the whole course.

## Bonus Challenges

- Open two videos at once. How does the chart change?
- Pause a video and wait. Does the traffic stop immediately, or keep going for a few seconds? Why?
- Turn off Wi-Fi for 10 seconds, then turn it on. What do you see?
- Predict the chart for a music stream, a video call, and a file download. Try each and check yourself.

## Glossary

- **Packet**: a small chunk of data with an address on it
- **Sniffer**: a tool that listens to and records packets going by
- **Protocol**: an agreed set of rules for how packets are formatted and exchanged
- **Buffer**: data a program downloads ahead of time so it can use it later
- **Baseline**: the normal background level of traffic when you're not doing anything
- **Bytes**: the unit used to measure data size (the Length column)
