# Sunrise Lamp

Programmable sunrise and sunset lamp developed with **Python 3** on a **Raspberry Pi 3 Model B+**. It controls a WS2812B LED strip through a local web interface and automates a daily sunrise and sunset.

The project was designed, assembled and programmed mainly by me.
The web interface, scheduled automation and all lighting modes have been tested on real hardware.

It includes system configuration, terminal-based Python programming, a
Flask web server, LED control, scheduled automation and the installation
of Kavita as a personal book server.

## Objective

Create a lamp that simulates a gradual sunrise to facilitate the wake up, with remote control from a browser and without depending on external applications.

## Features

- Turn the lamp on and off from a local server.
- Daily automatic dawn of 30 minutes.
- Daily automatic sunset of 30 minutes.
- Sunrise and sunset manuals from the web interface.
- Brightness control.
- Color and brightness selection in standard mode.
- Reading, relaxation, rainbow and theatre-chase modes.
- Quick sunrise and sunset demos.
- Kavita installation to access a personal book library.
  
## Hardware

- Raspberry Pi 3 Model B+
- WS2812B LED strip, 32 LEDs in four modules of 8 LEDs
- External 5 V power supply (3 A recommended) for the LEDs
- 74AHCT125 level shifter
- 1000 µF electrolytic capacitor (6.3 V or higher)
- 330–470 Ω resistor
- Cables and soldering board
- microSD card
- External hard drive for Kavita (connected only when adding new books).

The LED data line uses GPIO18 (physical pin 12) of the Raspberry Pi.

<img width="300" height="300" alt="IMG_9316" src="https://github.com/user-attachments/assets/7c2c4ea6-afbd-44d9-b91f-d787d88cd5f8" />

## Software used

- Raspberry Pi OS
- Flask
- rpi_ws281x
- HTML and CSS
- Terminal
- Python virtual environment
- Kavita, self-hosted digital library server

## How it works

1. The Raspberry Pi 3B+ connects to the Wi-Fi network.
2. The program controls the WS2812B LED strip using the `rpi_ws281x` library.
3. Flask serves a local web interface on port 5000.
4. From a browser, you can send commands to turn the lamp on or off,
   adjust brightness, change colour or start the available modes.
5. A single background loop checks the real system clock every 15 seconds and starts the sunrise at 06:45 and the sunset at 19:30 (within a 5-minute window, once per day).
6. Kavita is installed on the same Raspberry Pi so books can be accessed from other devices on the network.

<img width="300" height="170" alt="cinema_mode" src="https://github.com/user-attachments/assets/9b1dec57-b33b-4529-8da3-4a547ffda12f" />

*cinema mode*

## Wiring and electronics

The LED strip is powered by an external 5 V supply, and the data line goes through a 74AHCT125 level shifter.

### Current setup

```text
5 V supply (+) ── +5V strip ── VCC 74AHCT125
5 V supply (–) ── GND strip ── GND 74AHCT125 ── 1OE ── GND Raspberry Pi

GPIO18 ── 1A (74AHCT125)
1Y (74AHCT125) ── 330–470 Ω ── DIN strip

+5V ── 1000 µF capacitor ── GND   (close to the strip power input)
```

### Why each connection exists

| Connection | Reason |
|---|---|
| Common GND | The data signal is a voltage measured against a reference. All devices must share the same ground. |
| Separate 5 V supply for the strip | 32 LEDs can draw about 2 A, more than the Pi should supply. The Pi keeps its own micro-USB power supply. |
| 74AHCT125 between GPIO18 and DIN | The Pi outputs 3.3 V logic, while WS2812B expects a high level close to 5 V. The chip shifts the signal. |
| 330–470 Ω resistor on DIN | Limits current spikes and protects the first LED's data input. |
| 1000 µF capacitor across 5 V and GND | Absorbs the inrush current when the LEDs turn on. Observe polarity. |
| 1OE tied to GND | Keeps the buffer output permanently enabled. |

DIN is the data input of the first LED in the strip. The Raspberry Pi keeps
its own micro-USB power supply; only GND is shared with the LED supply.

The 5 V of the LED supply is never connected to the Pi's 5 V pin: only GND is shared.

<img width="500" height="350" alt="sunrise_lamp_schematic" src="https://github.com/user-attachments/assets/46dc6d59-4b5d-4ebf-8d1a-07033b7a52c2" />

*Wiring schematic*

### Power-up order

Connect GND first, then 5 V, and finally the data line.
   
<img width="300" height="300" alt="IMG_9315" src="https://github.com/user-attachments/assets/a2b2c06b-7bee-4a04-a49a-b460526f2156" />
<img width="300" height="300" alt="IMG_9314" src="https://github.com/user-attachments/assets/d669c69b-48e7-4728-9b05-e5c80eb2d160" />

## Repository structure

```text
sunrise-lamp/
├── app.py
├── leds.py
├── config.py
├── start-server.sh
├── templates/
│   └── index.html
├── static/
│   └── images/
└── README.md
```

## Installation

### 1. Prepare the Raspberry Pi

1. Install Raspberry Pi OS on a microSD card.
2. Connect the Raspberry Pi to the Wi-Fi network.
3. Update the system:

```bash
sudo apt update && sudo apt upgrade -y
```

4. Install Python and pip:

```bash
sudo apt install python3 python3-pip -y
```

### 2. Create a virtual environment

During installation, I found that the system did not allow Python
dependencies to be installed directly. I created a virtual environment to
isolate the project dependencies:

```bash
python3 -m venv ws2812-env
source ~/ws2812-env/bin/activate
```

### 3. Install dependencies

```bash
pip install flask rpi_ws281x
```

### 4. Configure the project

Create or edit `config.py` to set the LED configuration and automation
schedules.

### 5. Run the lamp

`rpi_ws281x` needs root access to the Pi's hardware, so the app is started with `sudo` and the virtual environment's own Python. The repository includes a launcher that does this and stops any previous instance first:

```bash
chmod +x start-server.sh
./start-server.sh
```

Check that it is running and watch the log:

```bash
pgrep -af app.py
tail -f app.log
```

The program writes its output to `app.log` and starts the web server.

## Use

1. Connect the Raspberry Pi to its micro-USB power supply and the LED strip to its 5 V supply.
2. Wait for the Raspberry Pi to connect to the network.
3. Open the lamp’s local web address in a browser.
4. Use the controls to turn the lamp on or off, adjust brightness, change
   colour or start the available modes.
5. Access Kavita from its local address to read your books.

<img width="300" height="600" alt="IMG_9290" src="https://github.com/user-attachments/assets/cc8af8d5-3499-4e21-b885-d73a279f235c" />

## Automation

The program includes two daily automations:

| Function | Time | Duration | Result |
|---|---:|---:|---|
| Automatic sunrise | 06:45 | 30 minutes | The light gradually increases and stays on |
| Automatic sunset | 19:30 | 30 minutes | The light gradually decreases and turns off |

## Kavita

In addition to the lamp, I installed **Kavita** on the Raspberry Pi to create a personal reading server. Kavita is a self-hosted platform for organizing and reading books, comics and manga in different formats. 

Kavita is configured to listen only on the Raspberry Pi’s local interface. Remote access can be provided through a private network solution, without exposing the service directly to the Internet.

<img width="300" height="600" alt="IMG_9270" src="https://github.com/user-attachments/assets/e2d1c8c7-f806-4015-a4eb-5cb3c63e3b82" />


## Project status

The Flask web interface, scheduled automation and all lighting modes have been tested on the real hardware with the external 5 V supply and the 74AHCT125 level shifter.

## Learning

- Basic Raspberry Pi OS administration from the terminal.
- Python programming to control a WS2812B LED strip.
- Creating a local web server with Flask.
- Using threads for scheduled automation.
- Connecting devices to a Wi-Fi network.
- Installing and configuring self-hosted services.
- Using a virtual environment to manage dependencies.
- Hardware and software debugging.
- Soldering and connecting LED strips.
- Technical documentation and project organisation.
- Why long `sleep()` calls drift when the system clock jumps, and how to poll the real clock instead.
- Raspberry Pi has no RTC: after a power loss it boots with a stale time until NTP syncs.
- Writing systemd services with `time-sync.target` and `systemd-time-wait-sync.service`.
- Replacing `@reboot` cron jobs with proper services.
- Diagnosing time issues with `timedatectl`, `journalctl -u systemd-timesyncd` and `uptime -s`.
- Why `rpi_ws281x` needs root, and why `sudo` ignores an activated virtual environment unless you call its Python directly.

## Problems encountered

1. The Raspberry Pi did not connect correctly to Wi-Fi.
2. The LED intensity did not respond as expected.
3. The web server stopped responding.
4. Kavita was not accessible from another device.
5. Python did not allow dependencies to be installed directly without a
   virtual environment.
6. `ws2811_init failed with code -9 (Failed to create mailbox device)`: the WS2812B library needs root access to the Pi's hardware.
7. After unplugging the Pi, the automatic sunrise/sunset fired about 1.5 hours late.
   
## Applied solutions

- Checked network settings and Wi-Fi connection.
- Adjusted LED strip settings and brightness control.
- Restarted the server and checked active processes.
- Checked Kavita settings and access from the local network.
- Created a Python virtual environment to install and isolate dependencies.
- Run the app as root using the virtual environment's own Python, through the `start-server.sh` launcher.
- Replaced the two long-sleep threads with one loop that compares the real clock every 15 s (`auto_loop`) and runs each event once per day.

## Future improvements

- Add an HDC1080 temperature and humidity sensor.
- Add authentication to the web interface.
- Move schedules and configuration values to a separate configuration file.
- Improve thread management and effect stopping.
- Add a status panel showing the current colour, brightness and schedule. → done ✅, see [sunrise-status-dashboard](https://github.com/samhainsam/sunrise-status-dashboard)
- Add authentication and regular updates for Kavita.
- Configure automatic backups for the Kavita configuration and library.
- Start the app as a systemd service that waits for time sync (and optionally add a DS3231 RTC module).

## Related projects

- [sunrise-status-dashboard](https://github.com/samhainsam/sunrise-status-dashboard): health dashboard for this lamp. Reads the lamp's `/status` endpoint and shows its state.

## Security

The web server is intended for use on a private home network. It is not intended to be exposed directly to the Internet.

For remote access, the service can be made available through a private network solution. The public repository does not include private network addresses, credentials or configuration details.

## Authorship

Project developed mainly by samhainsam.

Thanks to [my husband](https://github.com/idrode) for his support in connecting properly all the cables in the electric schematic. 

## Project story

You can read more about the process and see additional photos here:

Another day, another project [Ko-fi](https://ko-fi.com/post/woooo-woooo-Im-excited-M8P528U65T) and [Stacker News](https://stacker.news/items/1596388)
[It's alive... IT'S ALIVE! My sunrise lamp is here! [Stacker News](https://stacker.news/items/1629269) and [Ko-fi](https://ko-fi.com/post/ITS-ALIVE-ITS-ALLIIIIIIIIIIVE-C5U12C67XE)

## Credits

- HDC1080 MicroPython driver: [mcauser/micropython-hdc1080](https://github.com/mcauser/micropython-hdc1080)
- Kavita: [kavitareader](https://kavitareader.com/)
- Artwork, background images, and visual design by [samhainsam](https://samhainsam.art)
- Made with love for a cozy Raspberry Pi setup. 💌
- Images are original artwork created for this project.
- Please do not reuse or redistribute them without permission.

## License

GNU General Public License v3.0
