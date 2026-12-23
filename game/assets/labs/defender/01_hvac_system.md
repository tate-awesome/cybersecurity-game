# Defender Lab 1: HVAC System

## Overview

To understand the cybersecurity behind a cybersystem, it is pertinent to understand the cybersystem itself. The contents of this lab will familiarize the user with the Cyber-ICS HVAC system. The HVAC system consists of a client (the room with a heater and thermometer) and a server (the thermostat). The goal of the system is to maintain the temperature of the room at the temperature that is set at the thermostat. The client at any given time knows the status of the heater and the temperature of the room. The server at any given time knows the temperature that is desired for the room.

Throughout this lab focus on the following topics:

- What variables control the system
- Where variables are stored and sent
- How variables are used to make computations

*Written responses are required for every prompt marked REQUIRED QUESTION.*

## Lab Procedures

1. Go to device's Wi-Fi and connect to ***AP-Config***
2. Open the CYBER-ICS application
3. Select the pulldown menu on the top right & select ***Open AP-Config Page***
4. Return to the app & Select ***Start ->***
5. Scroll to ***Defender Lessons*** & select ***1. Defender: HVAC System***
6. Read the ***Summary*** & ***Objectives*** section of this lesson
7. Look to the bottom of the page and click ***Open ->***. When the workspace opens, press ***Start*** on the ***AP Poll*** card in the ***Actions*** panel and wait for it to show Connected.
8. Go to your browser where the access point page is now open. If Operation Mode at the top of the page does not say HVAC, press ***→ HVAC***

### Client (Room with Heater and Thermometer) Variables

For the room to aid in maintaining the desired room temperature, it tracks what the thermometer is reading and stores the room's actual temperature. The room temperature value is updated internally to the client.

### Server (Thermostat) Variables

The server knows the desired temperature for the room at all times. It receives this value from the access point page. The server uses this knowledge to determine whether the heater should be turned on or off. The heater turns on when the temperature falls 0.5°F below the set point and turns off when it rises 0.5°F above the set point. Between those two values, the heater stays in its current state.

### Dependence of Shared Variables

We have discussed that the room tracks the live temperature and updates it based on the heater status, and that the server knows what the desired temperature for the room is and uses it to determine whether the heater should be turned on or off. For the server and the client to be able to make these calculations they need shared information from the other unit. In each loop, the room shares its current temperature reading, which includes a small amount of sensor noise, to the server. The server then uses the current temperature of the room and the desired temperature for the room to determine if the room's heater should be on or off, a control command. The server stores the control command, and the room reads it from the server, executes the heater command, and internally calculates how that changes the room's true temperature. To further understand the flow of information, refer to the diagram at the bottom of the lab guide when needed.

- **REQUIRED QUESTION: Which variables control whether the room heater turns on or off?**
- **REQUIRED QUESTION: Which HVAC variables are owned by the client, and which are owned by the server?**
- **REQUIRED QUESTION: What does the client compute as the HVAC system runs?**
- **REQUIRED QUESTION: What does the server compute as the HVAC system runs?**
- **REQUIRED QUESTION: How does the thermometer communicate room temperature to the server?**
- **REQUIRED QUESTION: How does the server regulate the heater using the target temperature?**
- **REQUIRED QUESTION: How can the temperature setpoint be changed?**

9. Navigate to the HVAC page and set a new temperature set point for the room

- **REQUIRED QUESTION: Using your knowledge from the reading, does the client or the server know what the temperature you just selected is?**
- **REQUIRED QUESTION: Internal to the device you answered above, what calculation will change due to the new temperature set point?**

10. Go back to the application workspace and observe the temperature on the graph
11. Observe the packet log and compare the values to what you see on the graph

- **REQUIRED QUESTION: For each non-time variable shown in the packet log, identify the device that owns it, the device to which it is sent (if any), and the calculation that uses it.**

12. Go back to the questions at the start of the lab and ensure you can answer them all
13. Continue to observe how the temperature changes as you change its set point

- **REQUIRED QUESTION: How does the temperature change around the target set point when it is left unchanged?**

### Visual Graphic of Model

![HVAC model: the client sends the actual room temperature to the server, which sends back a heater command](images/01_1_hvac_model.png)
