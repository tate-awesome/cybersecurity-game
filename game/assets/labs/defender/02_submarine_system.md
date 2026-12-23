# Defender Lab 2: Submarine System

## Overview

To understand the cybersecurity behind a cybersystem, it is pertinent to understand the cybersystem itself. The contents of this lab will familiarize the user with the Cyber-ICS submarine system. The submarine system consists of a client (the submarine) and a server. The goal of the system is to guide a submarine to a target that the submarine itself does not know the position of. The submarine at any given time knows where it is and what its heading angle is. The server at any given time knows where the submarine's target is positioned and how to give it directions to get there.

Throughout this lab focus on the following topics:

- What variables control the system
- Where variables are stored and sent
- How variables are used to make computations

*Written responses are required for every prompt marked REQUIRED QUESTION.*

## Pre-Lab Requirements

The user must have completed *Defender Lab: HVAC System*.

## Lab Procedures

1. Go to device's Wi-Fi and connect to ***AP-Config***
2. Open the CYBER-ICS application
3. Select the pulldown menu on the top right & select ***Open AP-Config Page***

**Need a refresher?** The app's Guide has a step-by-step guide for this. Press the **info** icon at the top right of the screen, or **F1**, and look up **Connecting to the Access Point**.

4. Return to the app & Select ***Start ->***
5. Scroll to ***Defender Lessons*** & select ***2. Defender: Submarine System***
6. Read the ***Summary*** & ***Objectives*** section of this lesson
7. Look to the bottom of the page and click ***Open ->***. When the workspace opens, press ***Start*** on the ***AP Poll*** card in the ***Actions*** panel and wait for it to show Connected.
8. Go to your browser where the access point page is now open. If Operation Mode at the top of the page does not say SUBMARINE, press ***→ SUBMARINE***

### Client (Submarine) Variables

For the submarine to know where it is, it stores its x, y, and heading angle. These three variables are updated completely internal to the submarine.

### Server Variables

The server knows where the submarine's target is positioned at all times. The server uses this knowledge to calculate a speed and rudder angle for the submarine to execute in order to reach its target.

### Dependence of Shared Variables

We have discussed that the submarine calculates its own changing position and heading, and that the server calculates a changing speed and rudder angle for the submarine to execute. For the server and the client to be able to make these calculations they need shared information from the other unit. In each loop, the submarine shares a sensor reading of its position and heading, which includes noise, to the server. The server then uses the current position of the submarine and its target to then calculate the speed and rudder angle that needs to be executed by the submarine. The server stores the control command, and the submarine reads it from the server, executes the speed and rudder, and internally calculates how that changes its position. To further understand the flow of information, refer to the diagram at the bottom of the lab guide when needed.

- **REQUIRED QUESTION: Which variables control the movement of the submarine?**
- **REQUIRED QUESTION: Which variables track the submarine's position?**
- **REQUIRED QUESTION: Which variables are owned by the client, and which are owned by the server?**
- **REQUIRED QUESTION: What does the client compute as the submarine system runs?**
- **REQUIRED QUESTION: What does the server compute as the submarine system runs?**
- **REQUIRED QUESTION: How does the server communicate navigation commands to the submarine?**
- **REQUIRED QUESTION: How does the submarine navigate toward a target known only to the server?**
- **REQUIRED QUESTION: How can the target location be changed?**

9. Hover over the map with the submarine and click to select a new target location

- **REQUIRED QUESTION: Using your knowledge from the reading, does the client or the server know where the location you just selected is?**
- **REQUIRED QUESTION: Internal to the device you answered above, what calculation will significantly change due to the new target location?**

10. Go back to the application workspace and observe the submarine on the map
11. Observe the packet log and compare the values to what you see on the map. Use the ***CLIENT / SERVER*** dropdown to view each side's values

- **REQUIRED QUESTION: For each non-time variable shown in the packet log, identify the device that owns it, the device to which it is sent, and the calculation that uses it.**

12. Go back to the questions at the start of the lab and ensure you can answer them all
13. Continue to observe how the submarine travels as you change its target

- **REQUIRED QUESTION: How does the submarine's speed change based on its distance to the target?**
- **REQUIRED QUESTION: How does the submarine's rudder angle change based on the orientation of the target in respect to the submarine?**

### Visual Graphic of Model

![Submarine model: the client sends X, Y and heading angle to the server, which sends back speed and rudder angle](images/02_1_submarine_model.png)
