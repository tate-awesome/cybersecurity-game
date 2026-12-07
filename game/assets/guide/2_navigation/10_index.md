# Index

## Testbed processor roles

|  | **System** | **What it sends** | **Controller** | **What it sends** |
| :-: | :-: | :-: | :-: | :-: |
| **Roles in the control system** | System | State | Controller | Commands |
| **In TCP terms** | Client | Initiates exchanges | Server | Replies |
| **In ModBus terms** | Master | Request data | Slave | Responds with data |
| **In the Submarine Model** | Submarine | Position and bearing | Controller | Speed and rudder |
| **In the HVAC Model** | House | Temperature | Controller | Heater on/off |

## GUI Terms

| Name | Description |
| :- | :- |
| Modal | A widget that is placed on top of the screen and blocks interaction with anything else until the user interacts with it |
| Overlay | A widget that is placed on top of the screen and can be dismissed by clicking outside of it |
| Toast | A widget that is placed on top of the screen and dismisses itself after a timer |
| Chip | A widget that is placed inside the content of the screen. It is usually draggable by mouse |
| Panel | A widget that is placed permanently inside the content of the screen |
| Panel Body | The main content area of the panel |
| Card | A small widget placed inside a panel. It groups content together, but isn't big enough to be its own panel |
| Sash | The draggable edge of a panel. It's what you grab when resizing a window. In this app, it's what you grab when resizing panels |
| Menu Bar | The thin strip along the top of a panel. It usually has a title and some useful buttons pertaining to the panel |
| Window Bar | The thin strip along the top of every window. It usually has the minimize, maximize, and close buttons in the top right corner |
| Footer | The thin strip along the bottom of some windows. It usually has useful information |
| Label | A widget containing read-only text |
| Entry | An editable textbox widget. It has muted placeholder text when empty |
| Combo Box | A drop-down list to pick one choice from, like Theme in Quick Settings |

## Window Bar buttons - right to left

| Button Symbol | What it does |
| :- | :- |
| Power Button | Opens a modal dialog for the user to close the app |
| Maximize/Restore | Switches between a maximized and a smaller window. Hidden in fullscreen |
| Minimize | Minimizes the window to the task bar |
| Info | Opens this guide at the part about the current page |
| Sliders | Opens the quick settings dropdown |

## Window Bar buttons - left to right

| Widget | What it does |
| :- | :- |
| Three horizontal lines | Opens the "pause menu" - an overlay with all the menu bar buttons spelled out in full words |
| Left Arrow | Back arrow - navigates to the previous page in history |
| Right arrow | Forward arrow - navigates to the next page in history |
| Title text | Official name of the current page |
| Bookmark | When full, it marks the current page as your favorite page. If you have a favorite page, there will be a shortcut button to your favorite page on the Title Page |
| Refresh button | Rebuilds the current page with the default layout. This is useful if you moved your panels around too much in a workspace |

## Quick Settings

| Section | Items |
| :- | :- |
| Display | Fullscreen, Zoom (− / % / +), Light or Dark Mode, Theme, Background |
| Network | Connect to Home Network, Stop All Actions, Access Point configuration page |
| App | Settings, Copy Screenshot, Report an Issue |

## Footer Items

| Item | What it shows | On click |
| :- | :- | :- |
| Page History | The page you're on | Previous and next pages - click one to go there |
| Wi-Fi | The network you're connected to, tagged **home** or **device** | Home and device network names, and **Connect to Home Network** |
| This Computer | This computer's IP address | IP address, MAC address and adapter, with Copy buttons |
| Running Now | The actions running on this page, by name | Each action, with a **Stop** button |
| DEV | Shown only in developer mode or with debug labels on | Developer mode, and the debug tools |
| Keybinds | | Every keyboard shortcut, and a link to change them in Settings |
| Zoom | The zoom level | Zoom Out, Reset and Zoom In |
| Fullscreen | Whether fullscreen is on | Turn it on or off |
| Session | How long the app has been open | When it started, and the action history table |
| Version | The build and version ID | Version, commit, branch, build date, and links |
