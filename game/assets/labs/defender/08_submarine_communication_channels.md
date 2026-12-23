# Defender Lab 8: Submarine Communication Channels

## Overview

Any cyber system with more than one device requires communication channels in order to share information. This requirement is the focal point of cyber vulnerability. In order to strengthen these communication channels, communication protocols are utilized. The Cyber-ICS module's Submarine system utilizes two such communication channels and protocols to bolster its defenses. The MODBUS and HTTP communication protocols are used to facilitate the transfer of information throughout the system. To understand how these communication protocols work, it is important to understand what a communication protocol is. As a top-level explanation, a communication protocol is a set of rules that are followed by communicators to facilitate the exchange of information. Organization of the flow of information is important to allow systems of all kinds to be able to share information regardless of their own inner workings. Without communication protocols, systems would not know how to extract useful information from data transmissions. A common tactic for high-risk communication channels is redundancy. Knowing that there is a possibility for communication channel 1 to be compromised, engineers will often build their systems to have a communication channel 1, 2, 3 . . . In our system there exists two such communication channels. The primary channel bridges between the client and the server and uses the MODBUS protocol over the air. The secondary channel links the client and the server through an access point communicating with HTTP.

Throughout this lab focus on the following topics:

- What is a communication channel and how does it involve a communication protocol
- How the information of the system is shared for each system
- How redundant communication channels is useful for cyber defense

*Written responses are required for every prompt marked REQUIRED QUESTION.*

## Pre-Lab Requirements

The user must have completed *Defender Lab: HVAC System, Defender Lab: Submarine System, Defender Lab: HVAC Encryption, Defender Lab: Submarine Encryption, Defender Lab: HVAC Passive Filtering,* *Defender Lab: Submarine Passive Filtering,* and *Defender Lab: HVAC Communication Channels*.

## Lab Procedures

1. Go to device's Wi-Fi and connect to ***AP-Config***
2. Open the CYBER-ICS application
3. Select the pulldown menu on the top right & select ***Open AP-Config Page***

**Need a refresher?** The app's Guide has a step-by-step guide for this. Press the **info** icon at the top right of the screen, or **F1**, and look up **Connecting to the Access Point**.

4. Return to the app & Select ***Start ->***
5. Find ***Defender Lessons*** & select ***8. Defender: Submarine Communication Channels***
6. Read the ***Summary*** & ***Objectives*** section of this lesson
7. Look to the bottom of the page and click ***Open ->***. When the workspace opens, press ***Start*** on the ***AP Poll*** card in the ***Actions*** panel and wait for it to show Connected.
8. Go to your browser where the access point page is now open. If Operation Mode at the top of the page does not say SUBMARINE, press ***→ SUBMARINE***
9. Navigate to the Submarine page and select a new target set point
10. Go back to the application workspace and observe the submarine on the graph
11. Repeat steps 9 & 10 multiple times to become familiar with the system response

### Components of a Communication Protocol

Some of the key components of a communication protocol are as follows:

- Data Formatting
- Addressing and Routing
- Timing and Synchronization
- Security Rules
- Error Handing

Each of these topics could be elaborated upon in detail; however, for the sake of this analysis only the general idea of these topics will be discussed.

**Data Formatting:** A communication protocol dictates data formatting by describing all required sections of information and exactly where they should sit within the data stream. This is most prevalent in the creation of data packets.

**Addressing and Routing:** For systems to be able to communicate with each other, they must know who they are communicating with. The communication protocol that is being used explains how systems should present themselves in order to connect between each system.

**Timing and Synchronization:** If each system chose to communicate at any time without reason, there would be no way to determine the order of information. To solve this problem the protocol will ensure that there are steps which must be followed before a transmission can be sent. For example, a protocol might ask for a client to be acknowledged by the server before it can begin sending information.

**Security Rules:** To ensure that the information shared between two systems can only be understood by the intended parties, there must be obfuscation of data. The communication protocol is in charge of describing the process used by each system to order and reorder the data.

**Error Handling:** There are many factors that can make a transmission flawed in nature. It is the job of the communication protocol to describe what characteristics categorize an errored transmission and where that error lies.

### MODBUS TCP

The word Modbus is derived from the term 'modular' and 'bus', describing the modular nature of data buses utilized by this protocol. The acronym TCP stands for transmission control protocol. Modbus TCP is an industrial communication protocol designed to allow communication over a standard ethernet network.

A communication channel using Modbus TCP will communicate with the following process:

1. Server initializes port 502 and listens for communication in Modbus format
2. Client sends SYN (synchronization) request to server
3. Server sends SYN-ACK (synchronization acknowledgment) to client
4. Client sends ACK (acknowledgment) to server

At this point the client is able to start sending packets and the server is awaiting information.

5. Client sends packet with data and a Modbus function request to server

(Note a function request essentially dictates what is desired of the communicator. For example a write request would ask the server to change a value to the value that is sent in the data portion of the packet. Where a read request would ask the server to send the value it has stored.)

6. Server parses the information and fulfills the function request
7. Server sends packet with acknowledgement and possibly data to the client
8. Client parses the information

At this point step 5-8 repeats itself until it is time to terminate the communication.

9. Client sends FIN (finish) request to server
10. Server sends FIN-ACK (finish acknowledgment)
11. Client sends ACK (acknowledgment) to server

Notice that this is a simplified overview of the process that doesn't address the intricacies of each individual activity. During each step of this communication process there are many additional rules being followed that are specific to the Modbus TCP process.

### HTTP

The acronym HTTP stands for hypertext transfer protocol. HTTP is an application-layer communication protocol designed to allow clients and servers to exchange information over a network. HTTP commonly operates over the transmission control protocol (TCP) on a standard ethernet network. In the Cyber-ICS system, the access point is the HTTP server, and both the submarine and its server connect to it as HTTP clients.

A communication channel using HTTP will communicate with the following process:

1. Server initializes port 80 and listens for HTTP communication
2. Client sends SYN (synchronization) request to server
3. Server sends SYN-ACK (synchronization acknowledgment) to client
4. Client sends ACK (acknowledgment) to server

At this point the client is able to start sending requests and the server is awaiting information.

5. Client sends an HTTP request containing a method and possibly data to the server

(Note an HTTP method essentially dictates what is desired of the server. For example a POST request would ask the server to accept or process the data included in the request. Where a GET request would ask the server to return specified information.)

6. Server parses the information and fulfills the HTTP request
7. Server sends an HTTP response containing a status code and possibly data to the client
8. Client parses the information

At this point steps 5-8 repeat themselves until it is time to terminate the communication. In the Cyber-ICS system, each exchange opens a new connection, so the whole process repeats every time.

9. Client sends FIN (finish) request to server
10. Server sends FIN-ACK (finish acknowledgment)
11. Client sends ACK (acknowledgment) to server

Notice that this is a simplified overview of the process that doesn't address the intricacies of each individual activity. During each step of this communication process there are many additional rules being followed that are specific to the HTTP and TCP processes.

### Questions and Attack Setup

12. At this point using your knowledge from the readings answer the following questions:

- **REQUIRED QUESTION: What is a communication channel?**
- **REQUIRED QUESTION: What is a communication protocol?**
- **REQUIRED QUESTION: Describe the system flow of the MODBUS TCP channel.**
- **REQUIRED QUESTION: Describe the system flow of the HTTP channel.**
- **REQUIRED QUESTION: What is the difference between MODBUS TCP and HTTP?**

13. Move to the ***Actions*** panel and on the ***AP Tunnel*** box select ***Start***
    1. Observe the changes in the system

- **REQUIRED QUESTION: Comment on how the timing changes after activating the AP Tunnel. Note that the simulation also scales the submarine's speed and rudder in this mode, so its motion is not directly comparable.**

14. Navigate to the Submarine page and select a new target set point
    1. Observe the change in the system

- **REQUIRED QUESTION: Comment on the system response after changing the set point.**

15. Toggle off the AP Tunnel and move to the ***Actions*** panel. Run ***NMap*** to find the target and host addresses, enter them as ***Target IP 1*** & ***Target IP 2*** on the ***ARP Spoof*** box, select ***Start***, and wait for its dot to turn green. If the ***NFQ Hook*** box is not shown, press ***Sort Cards*** in the panel's menu bar and select ***NFQ Hook***. Then on the ***NFQ Hook*** box select ***Start***
16. Move to the *Register Table* panel. In the menu bar, select the *Register Presets* dropdown and choose *Submarine.* This will hide unused registers and add units to the displays. If the panel is empty, press *Sort Forms* in its menu bar and select *Readings* and *Modifiers*.

**Need a refresher?** The app's Guide has a step-by-step guide for this. Press the **info** icon at the top right of the screen, or **F1**, and look up **NFQ Hook**.

17. Scroll to the ***Modifiers*** box. Select *Start Modifying*.
18. In the row for the *Speed* register, set the multiplier to 0 and the offset to 20. Then press *Save Modifiers*.

- **REQUIRED QUESTION: Describe what the controller sends, what the submarine sees, and what the submarine does when it receives this command.**
- **REQUIRED QUESTION: Describe how the SUBMARINE ERROR DETECTION FLAGS change during the attack. A flag may light only briefly, so watch closely. Why might a flag clear while the attack is still running?**

### Communication Channel 1 (Over the Air Through MODBUS)

The first communication channel directly links the client and the server using the MODBUS protocol. The submarine knows where it is and where it is moving in terms of an X and Y position as well as its current heading. The position information is sent to the server where it is used to compute a velocity and rudder angle for the submarine to reach its target. The server then stores the computed velocity and rudder angle, and the submarine reads them from the server. This is visualized in the graphic below.

![MODBUS channel: the submarine sends X, Y and heading to the server, which sends back velocity and rudder angle](images/08_1_modbus_channel.png)

19. View how the system responds to an attack

- **REQUIRED QUESTION: How is information shared in the MODBUS TCP channel?**
- **REQUIRED QUESTION: Where/how is this information flow being altered by the attacker?**

20. Move to the ***Actions*** panel and on the ***AP Tunnel*** box select ***Start***, leaving ***ARP Spoof*** and ***NFQ Hook*** running so that the attack is still being attempted. The AP Tunnel turns the submarine error detection flags off, so a grey flag does not mean that the attack has ended

- **REQUIRED QUESTION: Notice how the system responds to the new communication channel?**
- **REQUIRED QUESTION: What did you just change by pressing this button?**
- **REQUIRED QUESTION: Why does this change allow the system to work properly?**

### Communication Channel 2 (Access Point Through HTTP)

The second communication channel links the client and the server through an access point using HTTP as its communication protocol. As before, the exact same information is exchanged, however, a middle man is required. An added layer of security for this communication channel exists in the fact that it utilizes a separate communication protocol (HTTP) to the MODBUS channel. This defeats an attack that only changes MODBUS values. However, the HTTP channel is not encrypted, so it could still be attacked in a different way. This is visualized in the graphic below.

![HTTP channel: position, heading, velocity and rudder angle pass between the submarine and the server through the access point](images/08_2_http_channel.png)

21. Now that you are using the HTTP communication channel answer the following:

- **REQUIRED QUESTION: How is information shared in the HTTP communication channel?**
- **REQUIRED QUESTION: How does the Submarine system use two separate communication channels?**
- **REQUIRED QUESTION: How can redundant communication channels improve system security?**
- **REQUIRED QUESTION: How can an attack be diverted through an alternative communication channel in the Submarine system?**

22. Ensure you can comfortably answer all questions posed at the start of the lab
