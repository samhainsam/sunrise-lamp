# sunriselamp

Programmable sunrise lamp developed with **Python** on a  **Raspberry Pi 3 Model B+**
The project was designed, assembled, programmed and tested mainly by me.

It includes system configuration, programming in Python from the terminal, the creation of a web server and the installation of Kavita as personal book server.

## Objective

Create a lamp that simulates a gradual sunrise to facilitate the wake up, with remote control from a browser and without depending on external applications.

## Functionalities

- On and off of the lamp from a local website.
- Control of light intensity.
- Programming of ignition schedules.
- Local web server to interact with the device.
- Connecting the Raspberry Pi to the Wi-Fi network.
- Installation of Kavita to access a personal library of books from other devices.

## Used hardware

- Raspberry Pi 3 Model B+
- [LED strip / power LED / LED module]
- [Power or source module]
- Cables
- microSD card

The Raspberry Pi 3B+ includes a 40-pin GPIO connector, dual Wi-Fi

Band and support for Python programming. [61][62][68]

## Software used

- Raspberry Pi OS
- Python 3
- Terminal
- [Python libraries used: RPi.GPIO, Flask, rpiconfig.]
- HTML and CSS for the web interface
- Kavita, self-hosted digital library server

## How it works

1. The Raspberry Pi 3B+ connects to the Wi-Fi network.
2. A program in Python controls the GPIO pins and the light intensity.
3. A local web server receives commands from the browser.
4. When you open the IP address of the Raspberry Pi, an interface appears to
Turn on, turn off or regulate the lamp with different sets of preconfigured lightening.
5. Kavita is installed on the same Raspberry Pi to consult books from other devices on the network.

## Repository structure

```text

Sunrise-lamp/

├── README.md

├── sunrise_lamp.py

├── web_server.py

├── config_example.py

├── requirements.txt

├── static/

│└── index.html

├── images/

│ ├── lamp.jpg

│├── wiring.jpg

│ └── web_interface.png

└── docs/

└── wiring.md

```

## Installation

### 1. Prepare the Raspberry Pi

1. Install Raspberry Pi OS on a microSD card.
2. Connect the Raspberry Pi to the Wi-Fi network.
3. Update the system:

```bash

Sudo apt update && sudo apt upgrade -y

```

4. Install Python and the necessary dependencies:

```bash

Sudo apt install python3 python3-pip -y

Pip install -r requirements.txt

```

### 2. Set up the project

Copy the configuration template:

```bash

Cp config_example.py config.py

```

Edit `config.py` with GPIO pins, maximum intensity and schedules that you want to use.

### 3. Run the lamp

```bash

Python3 sunrise_lamp.py

```
The program will display information on the terminal and start the web server.

## Use

1. Connect the lamp to the power supply.
2. Wait for the Raspberry Pi to connect to the network.
3. Open `http://DIRECCION_IP_DE_LA_RASPBERRY` in a browser.
4. Use the controls to turn on, off, or adjust the intensity.
5. Access Kavita from its local address to read your books.

## Kavita

In addition to the lamp, I installed **Kavita** on the Raspberry Pi to create a personal reading server. Kavita is a self-hosted platform for organizing and reading books, comics and manga in different formats. 

This allows access to the library from other devices connected to the same network, without relying on external services.

## Learning

- Basic administration of Raspberry Pi OS from the terminal.
- Python programming to control hardware using GPIO.
- Creation of a local web server.
- Connecting devices to a Wi-Fi network.
- Installation and configuration of self-hosted services.
- Hardware and software debugging.
- Technical documentation and organization of a project.
- Soldering and connecting correctly the LED strips into each other and then to the Raspberry Pi so it showed properly on the programming. 

## Problems encountered

1.The Raspberry Pi did not connect correctly to Wi-Fi
2.The intensity of the LED did not respond as expected
3.The web server stopped responding
4.Kavita was not accessible from another device

## Applied solutions

- [Explan how you solved each problem]

- [Add screenshots of the terminal, code or web interface]

  ## Security

The web server and Kavita are designed for use on a local network. They shouldn't be exposed directly to the Internet without additional measures, such as authentication, strong passwords, HTTPS and regular updates.

## Authorship

Project developed mainly by samhainsam.

Thanks to [your husband's name] for his support in soldering and connecting properly into the GPIO's the first batch.

## License

[MIT or other license, or "Personal project; free use with attribution."]
