# Connecting to the Access Point

The Access Point (the **AP**) is the lab hardware's own Wi-Fi network. It links the client and the server, and it has a web page where you set the goal for each system. Every defender lesson starts by joining it.

## How to use it

1. Open your computer's Wi-Fi menu and connect to **AP-Config**. If your workspace has a **WiFi Switch** card, that does the same job.
2. In the app, open **Quick Settings** (the sliders symbol at the top right) and choose **Open AP-Config Page**. In a workspace, the same button is also in the window bar. The page opens in your web browser.
3. Go to **Workspaces**, find your lesson under **Defender Lessons**, read its summary and objectives, and open it.
4. On the **AP Poll** card, press **Start**. Its dot turns green and the card reads **Connected** once the AP answers.
5. In the browser, go to the **HVAC** or **Submarine** page - whichever your lesson is about - and set a new goal.
6. Return to the workspace and watch the readings respond.

Keep the browser page and the app open side by side. Most lessons move between them.

## What each one is for

- **The AP page, in your browser** - where you choose the goal: the HVAC temperature set point, or the submarine's target.
- **The app** - where you watch the system, and where you turn its defenses on and off.

## How to troubleshoot

- **The AP page does not load.** You are probably not on the AP's network. Check which network you are connected to in the window footer. The page's address is `http://192.168.4.1`.
- **Your computer keeps leaving the network.** The AP has no internet connection, and some computers switch back to a network that does. Choose to stay connected if you are asked, and turn off automatic joining for your home network during the lesson.
- **AP-Config is not in the Wi-Fi list.** Check that the lab hardware has power. After it turns on, give it a few seconds to start.
- **The page loads but the app shows nothing.** They connect separately. Start the **AP Poll** card.
- **The workspace shows the wrong system.** The AP runs one system at a time. On the AP page, press the mode button (**→ HVAC** or **→ SUBMARINE**) to change to the one your lesson is about.
- **It asks for a Wi-Fi password.** Your instructor has it.
- **The address is right but nothing answers.** A VPN or firewall can block local addresses. Turn the VPN off while you work.

## How it works

Joining AP-Config puts your computer on the same small network as the client, the server, and the AP. The AP is always at `192.168.4.1` there. Your browser and the app both talk to it over HTTP, the same protocol an ordinary web page uses: the browser asks for pages, and **AP Poll** asks for data.

## Why it's in the app

The **Open AP-Config Page** button saves you from remembering an address, and it is in Quick Settings so that you can reach it from any page. The goal stays on the AP's page because it belongs to the control system. The app is your window onto that system, not a part of it.
