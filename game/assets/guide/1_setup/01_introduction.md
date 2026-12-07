# Introduction

The **Cyber-ICS Platform** is a hands-on training game about attacking and defending industrial control systems (ICS). It runs on your computer and works with real network traffic from a small testbed setup.

The lab setup is detailed further in other documents, but it's essentially a control system communicating over a private WiFi network using TCP/ModBus. We currently have two control system models available: a submarine steering towards a target position, and an HVAC system steering towards a target temperature. The control systems are separated into two different processors: the "system" and the "controller". The "controller" is the processor that receives the state of the system, calculates the appropriate command to get the system closer to the target, and sends commands. The "system" is the processor that receives commands, calculates how the system reacts to the commands, and sends the state of the system. Throughout the documentation, it's useful to talk about the two processors at different levels, so here's a useful chart to clarify what processor runs what roles.

|  | **System** | **What it sends** | **Controller** | **What it sends** |
| :-: | :-: | :-: | :-: | :-: |
| **Roles in the control system** | System | State | Controller | Commands |
| **In TCP terms** | Client | Initiates exchanges | Server | Replies |
| **In ModBus terms** | Master | Request data | Slave | Responds with data |
| **In the Submarine Model** | Submarine | Position and bearing | Controller | Speed and rudder |
| **In the HVAC Model** | House | Temperature | Controller | Heater on/off |

The goal is to make ICS security visible. Textbooks describe attacks like ARP spoofing or command injection. Here you carry them out and then defend against them, on equipment where a mistake costs nothing.

**Use it only on the project's own lab devices** or other networks you have permission to test. The tools are real, and they behave the same way on any network.

This chapter covers installing the app, launching it, and finding your way around the screen. Later chapters cover individual pages and lessons.
