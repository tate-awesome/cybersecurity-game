# Troubleshooting

These are the problems you're most likely to hit while installing the app and launching it for the first time. Most come from three causes: a missing `assets/` folder, no administrator rights, or Nmap or Npcap not installed.

### The app won't start

- **It closes at once, or nothing happens.** The `assets/` folder isn't next to the .exe. Unzip the whole build again rather than copying only the .exe out of it.
- **You ran it from inside the zip.** Windows lets you open an .exe inside a zip without extracting it, but the app can't find its files that way. Extract the zip first.
- **Windows shows "Windows protected your PC".** The build isn't signed, so SmartScreen warns about it. Click **More info**, then **Run anyway**.
- **Your antivirus deletes or blocks the .exe.** Some antivirus tools flag apps packaged this way. Restore it from quarantine and allow it, or add the app's folder as an exception.

### Saved work disappears, or a "permission denied" error appears on launch

The app writes `user_data/` next to the .exe. If the app sits in a protected folder such as Program Files, it can't. Move the whole folder somewhere you own, such as Documents.

### No administrator prompt, or you clicked No

The app still opens, but scanning, sniffing and the attack tools fail with permission errors. Close the app and open it again, then click **Yes** on the prompt. You can also right-click the .exe and choose **Run as administrator**. On Linux and macOS, enter your password when sudo asks.

### "Install NMap" error

The app looks for Nmap only when it starts, and it couldn't find it.

1. Install Nmap as described in Device Setup.
2. Close the app completely and open it again. An app that was already open won't see the new install.
3. Still not found? Open a new terminal and run `nmap --version`. If that fails too, Nmap isn't on your PATH. Reinstall it, or add its folder to PATH. On Windows the folder is usually `C:\Program Files (x86)\Nmap`.

### Scans or the sniffer fail on Windows even as administrator

Npcap, the packet capture driver, is missing. Reinstall Nmap and keep **Npcap** checked, or install it on its own from [npcap.com](https://npcap.com) in *WinPcap API-compatible mode*. Restart the app afterward.

### The IP forwarding check doesn't print 1

- **You get an "access denied" error.** PowerShell wasn't opened with **Run as administrator**. Open it that way and run the `Set-ItemProperty` command again.
- **It printed 1, but forwarding still doesn't work.** The setting only takes effect after a restart. Restart your computer.

### Linux packages fail to install

- **apt can't find a package.** Run `sudo apt update` first, then the install command again.
- **The WiFi tools say Wi-Fi control is unavailable.** NetworkManager isn't running. Check it with `systemctl status NetworkManager`, then restart the app.

### Developer setup problems

- **`python` isn't recognized, or it's the wrong version.** Python isn't on your PATH, or another version comes first. Run `python --version`. On Windows, `py -0` lists installed versions, and you can create the venv with a specific one, for example `py -3.13 -m venv venv`.
- **PowerShell won't run the activate script.** Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then activate again.
- **`pip install` fails on netfilterqueue (Linux).** It builds from source. Run `sudo apt install libnetfilter-queue-dev python3-dev`, then install the requirements again.
- **`ModuleNotFoundError` when you run main.py.** The venv isn't active, so a different Python is running. Activate it, then run `python main.py` from the `game/` folder.
- **Relaunching as administrator loses the venv.** An elevated window starts a fresh shell. Open your terminal or editor as administrator first, then activate the venv and run the app from there.
