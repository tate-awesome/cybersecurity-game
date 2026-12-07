# Quick Setup

To run the app you need the build, Nmap, and administrator rights, plus one system setting for your platform. The same steps are on the **Start Here!** workspace inside the app.

### 1. Get the app

1. Download the newest Windows build from the project's **latest-build** release on GitHub.
2. Unzip it. Keep the `assets/` folder next to the .exe, because the app can't run without it.
3. Your saved work goes in a `user_data/` folder that the app creates next to the .exe. Screenshots you take with **F2** are saved there too, in `user_data/screenshots`. Put the app somewhere you can write to, such as your Documents folder.

### 2. Device Setup

Some tools need a little setup outside the game first. On any system, install [Nmap](https://nmap.org/download) so the network scanner works.

- **Windows:** when the Nmap installer offers **Npcap**, keep it checked. The scanner, sniffer and attack tools all use Npcap to capture packets. If you install Npcap separately, choose *WinPcap API-compatible mode*.
- **Linux (Ubuntu/Debian):** `sudo apt install nmap`

The app only checks for Nmap when it starts, so restart it after installing.

### 3a. Linux

The WiFi tools talk to NetworkManager. On Ubuntu or Debian, install it and the libraries the game uses to reach it:

```
sudo apt-get install -y network-manager gir1.2-nm-1.0 libcairo2-dev libgirepository-2.0-dev gobject-introspection
```

### 3b. Windows

To run a man-in-the-middle attack, your computer has to forward packets that aren't meant for it. Turn that on from a PowerShell window opened with **Run as administrator**:

```
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters" -Name IPEnableRouter -Value 1 -Type DWord
```

To check that it worked, run the command below. It should print 1. Restart your computer afterward for the change to take effect.

```
Get-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters" -Name IPEnableRouter | Select-Object IPEnableRouter
```

### 4. Launch it

1. Double-click the .exe. The app asks for administrator rights (on Linux and macOS it asks for sudo). Accept, because capturing and sending raw packets needs those rights.
2. If you decline, the app still opens, but scanning, sniffing and the attack tools may fail.
3. The title screen appears. Choose **Select Workspace**, then open **Start Here!**.
