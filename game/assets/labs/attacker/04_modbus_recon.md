# Attacker Lab 4: Modbus Recon

## Goals

After this lesson, a student should be able to:

- Explain Modbus in one sentence: an agreed way to interpret bytes as "read this register" or "write this register," nothing more mysterious.
- Look at the live Modbus data table and say what type of physical system is being controlled, from the numbers alone.
- Pause the packet console, point to any packet, and say whether it carries real data or is just plumbing (an acknowledgment, or a request with no payload).
- Reconstruct one full control cycle — the match between a client's reads/writes and the server's responses — packet by packet, down to the MAC address and register value.

Before starting, a student should have completed the network recon and ARP-spoofing labs, so the Modbus table and packet console are already populating with intercepted traffic.

## Background: Modbus Is Just a Protocol

A protocol is an agreed way to interpret and build data into useful information — nothing more mysterious than that. Modbus arranges that agreement around two roles and one kind of storage:

- **Client / Server.** The client asks; the server answers. The server never starts a conversation.
- **Registers.** The server holds its whole state in numbered registers (boolean coils or integer holding registers). Every Modbus packet is ultimately about one of these: read it, or write it.

In this course's control system, the physical world and the controller sit on opposite sides of that relationship: the client senses the world and writes that state to the server; the server uses the updated state to calculate the next instruction; the client then reads that instruction back. One control cycle is therefore always four messages, in this order:

**write request → write response → read request → read response**

| Message | Who sends it | What it means |
|---|---|---|
| Write request | Client → Server | "Make register X this." Carries the sensed value. |
| Write response | Server → Client | "OK." Acknowledgment only. |
| Read request | Client → Server | "What is register Y?" No payload, just the ask. |
| Read response | Server → Client | "Y is this." Carries the instruction. |

## Part 1 — Find the System from Its Registers

1. Open the app and the **Modbus Recon** workspace.
2. Run recon, then start ARP spoofing and sniffing to get a steady flow of intercepted packets. (See the ARP spoofing lab if you get stuck.)

**Need a refresher?** The app's wiki has a step-by-step guide for this. Press the **info** icon at the top right of the screen, or **F1**, and look up **ARP Spoof**.

3. Watch the **Modbus Data** table populate. Each register shows a **received** value, a **sent** value, and a **command**:
    - *Received* — the register's value in the packet as your machine received it.
    - *Sent* — the register's value in the packet as your machine sent it onward.
    - *Command* — what kind of Modbus transaction last touched that register.
4. Using the data-flow table below, work out which rows are read responses and which are write requests — those are the only rows with real information in them.
5. Study the numbers themselves. For each register with data, ask:
    - Is it steady, drifting, cyclical, or effectively random?
    - What kind of physical quantity would produce numbers that look like that?
6. Click **Configure Registers** at the top of the panel. Hide any register that isn't updating — a quiet register just adds noise to the table.
7. Open the stripcharts. Reset the ICS device a few times and watch how the variables respond:
    - Which variables settle to a steady state?
    - Does one variable's value depend on whether another is high or low?
8. **Hint:** the system is either a temperature controller or a submarine driver. Based on the registers and their behavior, which is it — and what's your evidence?
9. Once you've identified the system, minimize the table and stripcharts so the packet console has the screen.

## Which Packets Actually Matter

Four messages move every cycle, but only two of them carry information worth reading:

| Transaction | Carries data? | Direction |
|---|---|---|
| Write request | Yes — the value being written | System/sensor → Controller |
| Write response | No — plain acknowledgment | Controller → System |
| Read request | No — just asks for a value | System/affector → Controller |
| Read response | Yes — the value being read | Controller → System/affector |

So: **writing moves data from the system to the controller, and reading moves data from the controller to the system.** When you're scanning the packet console, the write request and the read response are where you look; the write response and read request are just plumbing holding the conversation together.

## Part 2 — Walk One Control Cycle Packet by Packet

10. In the packet console, filter for **Protocol: Modbus Request, Modbus Response**. Turn on the **Direction**, **IP Src/Dst**, **Command**, and **Modbus Info** columns.
11. Pause the console and find one full control cycle — eight packets that alternate **in** and **out** while the other columns stay the same shape. Any client request can be the first packet of a cycle; a cycle just needs to run through reads and writes on different registers without repeating a command. Take a screenshot.
12. For each packet in your screenshot, write one line describing what it is and what you (the attacker) do with it. For example:
    1. Client's read hreg_6 request comes in.
    2. Forward it to the server.
    3. Server's read hreg_6 response comes in — hreg_6 = 100.
    4. Forward it to the client.
    5. Client's write hreg_10 = 7000 request comes in.
    6. Forward it to the server.
    7. Server's write hreg_10 = 7000 response — OK.
    8. Forward it to the client.
13. Before moving on, identify the IP and MAC address of the client, the server, and your own machine (the attacker). You'll need all three for the table below.

This is the same hop the design doc walks through for every packet in a cycle — the sniffer and the NFQ callback are watching different stages of this same trip, which is why they can disagree about what a packet "is."

## Record a Cycle: The Table

Unpause the console, then pause again to capture a fresh cycle. Screenshot it, then fill in one row per packet using what you labeled in Part 2. A completed first two rows look like this:

| Frame # | Packet # | Txn # | Direction | IP src | IP dst | MAC src | MAC dst | Command | Req/Resp | First in cycle? | Changes register? | Register(s) | Value |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | Receiving | master | slave | master | attacker | Read | Request | TRUE | FALSE | HRegs | — |
| 2 | 1 | 1 | Sending | master | slave | attacker | slave | Read | Request | FALSE | FALSE | HRegs | — |
| 3 | | | | | | | | | | | | | |
| 4 | | | | | | | | | | | | | |
| 5 | | | | | | | | | | | | | |
| 6 | | | | | | | | | | | | | |
| 7 | | | | | | | | | | | | | |
| 8 | | | | | | | | | | | | | |

Column meanings:

- **Frame #** — the Nth packet in the air for this cycle (1–8).
- **Packet #** — the transaction's internal packet count (1–4); request and response share a number.
- **Txn #** — which of the two transactions in this cycle (1 = read, 2 = write), incrementing per client request.
- **Direction** — whether your machine is receiving this packet or sending it onward.
- **First in cycle?** — TRUE only for the very first packet you captured.
- **Changes register?** — TRUE only where real data actually crosses this hop (see the data-flow table above).

## Answer Key

A completed cycle, with the attacker's own MAC inserted at every hop:

| Frame | Packet | Txn | Observer | Direction | IP src | IP dst | MAC src | MAC dst | Command | Req/Resp | First? | Changes reg? | Variables | Values |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | sniffer | Receiving | master | slave | master | attacker | Read | Request | TRUE | FALSE | HRegs | X (backfilled) |
| 2 | 1 | 1 | sniffer | Sending | master | slave | attacker | slave | Read | Request | FALSE | FALSE | HRegs | X (backfilled) |
| 3 | 2 | 1 | sniffer | Receiving | slave | master | slave | attacker | Read | Response | TRUE | FALSE | HRegs (inferred) | X |
| 4 | 2 | 1 | sniffer | Sending | slave | master | attacker | master | Read | Response | FALSE | TRUE | HRegs (inferred) | X |
| 5 | 3 | 2 | sniffer | Receiving | master | slave | master | attacker | Write | Request | TRUE | FALSE | HReg | X |
| 6 | 3 | 2 | sniffer | Sending | master | slave | attacker | slave | Write | Request | FALSE | TRUE | HReg | X |
| 7 | 4 | 2 | sniffer | Receiving | slave | master | slave | attacker | Write | Response | TRUE | FALSE | HReg | X |
| 8 | 4 | 2 | sniffer | Sending | slave | master | attacker | master | Write | Response | FALSE | FALSE | HReg | X |

How to read it: packets 1–4 are the read transaction, packets 5–8 the write. **IP addresses never change at any hop** — Modbus still thinks it's talking directly to the other endpoint. Only the **MAC** address changes at each hop, because ARP spoofing operates at layer 2: every packet detours through the attacker's MAC before continuing to its real IP destination. "Changes register?" is TRUE on exactly two rows — frame 4 (the read response reaching the client) and frame 6 (the write request reaching the server) — matching the data-flow rule above: only the write request and the read response carry real data.

## Challenges

1. **REQUIRED QUESTION: Name the hidden packets. A full control cycle uses 8 packets over the air but posts up to 18 packets to the display when both registers are being modified. Explain where the extra packets come from.**
2. **REQUIRED QUESTION: Silent vs. visible. A real attacker's NFQ callback wouldn't post anything to a screen. List two reasons a student might still want to see every packet during a lesson, and one reason a real attacker would not.**
3. **REQUIRED QUESTION: Transaction matching. Given only MAC addresses and commands — no transaction numbers — describe the rule you'd use to pair each read request with its correct read response.**
4. **REQUIRED QUESTION: Sniffer vs. NFQ. The sniffer and the NFQ callback see the same packet in different states. Name one thing the sniffer sees that the NFQ never does, and vice versa.**

## Instructor Notes

- **What the student should take away.** Modbus is not a black box — it is four message types moving between two roles over registers that hold the system's whole state. Of those four, two are pure plumbing (write response, read request) and two carry everything interesting (write request, read response). A student who can say which is which from a raw console has gotten the point.
- **Sniffer vs. NFQ, shown live.** The sniffer logs packets as they cross the machine's layer-2 boundary (Ethernet frame in, Ethernet frame out). The NFQUEUE callback sees packets mid-route, after the MAC layer has already been stripped by the kernel — IP and above only. Running both at once, as this lesson does, is intentionally more exposed than a real attacker would be; mention that a silent NFQ with no display is the realistic version, once students have seen the instrumented one.
- **MITM push rule.** Only push to the Modbus buffer at preprocessing (the original inbound value) and postprocessing (the original or modified outbound value) — this keeps the table consistent with what the NFQ actually touches, rather than re-deriving values from the sniffer's higher-level view.
- **Common sticking point.** Students often expect IP addresses to change at each hop the way the MAC does; they don't — ARP spoofing only redirects layer 2, so Modbus, an application-layer protocol riding on IP, never sees the detour. Reinforce this before Step 13.
- **Timing.** Steps 1–9 (system identification) run roughly 20–25 minutes; Steps 10–16 (packet-level reconstruction) run 25–30. Plan a checkpoint after Step 9.
