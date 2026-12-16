# The Systems You Defend

The lab runs one of two physical systems at a time: the **HVAC** or the **submarine**. You cannot tell that something is wrong until you know what right looks like, so this page covers what each system is doing, which device each value comes from, and what passes between them.

## Client and server

Both systems are split the same way:

- The **client** is the physical thing - the room, or the submarine. It knows its own state and carries out commands.
- The **server** is the controller. It knows the goal and works out the commands.

Neither one can do its job alone. The client does not know the goal, and the server cannot see the state until the client reports it. That dependence is what an attacker exploits: change one value in transit and the device that receives it makes a correct decision about a false world.

## The HVAC system

The goal is to keep a room at the temperature set on the thermostat.

| Value              | Comes from | Sent to | Used to                                          |
|--------------------|------------|---------|--------------------------------------------------|
| Room temperature   | Client     | Server  | Decide whether the heater should be on           |
| Target temperature | Server     | -       | Compare against the room temperature             |
| Heater on/off      | Server     | Client  | Work out how the room's temperature changes next |

Each time around the loop, the room reports its temperature, the server compares it to the target, and the server sends back the heater command. The room applies it and its temperature changes.

**What normal looks like:** the temperature moves toward the target, then hovers around it as the heater switches on and off.

## The submarine system

The goal is to guide a submarine to a target that the submarine itself does not know about.

| Value            | Comes from | Sent to | Used to                                           |
|------------------|------------|---------|---------------------------------------------------|
| X and Y position | Client     | Server  | Work out the distance and direction to the target |
| Theta (heading)  | Client     | Server  | Work out how far the submarine has to turn        |
| Target position  | Server     | -       | Compare against the submarine's position          |
| Speed            | Server     | Client  | Move the submarine                                |
| Rudder angle     | Server     | Client  | Turn the submarine                                |

Each time around the loop, the submarine reports where it is and which way it is pointing, and the server sends back a speed and a rudder angle. The submarine applies them and works out its new position.

**What normal looks like:** the submarine turns toward the target and travels to it along a smooth path, and the speed and rudder change with its distance and angle to the target.

## How to change the goal

The goal is set on the AP's own page, not in the app (see **Connecting to the Access Point**):

- **HVAC** - open the HVAC page and set a new temperature set point.
- **Submarine** - open the Submarine page and click the map where you want the submarine to go.

Then come back to the workspace and watch the system respond. Do this a few times before you change anything else in a lesson. It is the quickest way to learn what a healthy response looks like.

## Why there are two

The HVAC has one number to watch and one on/off command, so a problem is easy to spot. The submarine has three values going one way and two coming back, and they affect each other. Every defense is taught on the simple system first and then on the harder one, so that you can separate the idea from the complexity of what it protects.
