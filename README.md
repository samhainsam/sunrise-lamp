# sunriselamp

Programmable sunrise and sunset lamp developed with **Python 3** in a **Raspberry Pi 3 Model B+**. Allows you to control an LED strip
WS2812B from a local web interface and automates a sunrise and a daily sunset.

The project was designed, assembled, programmed and tested mainly by me. It includes system configuration, programming from the terminal, the creation of a web server with Flask and the installation of kavita as a personal book server.

## Objective

Create a lamp that simulates a gradual sunrise to facilitate the wake up, with remote control from a browser and without depending on external applications.

## Functionalities

- On and off the lamp from a local website.
- Daily automatic dawn of 30 minutes.
- Daily automatic sunset of 30 minutes.
- Sunrise and sunset manuals from the web interface.
- Brightness control.
- Color and brightness selection in standard mode.
- Reading modes, relaxation and rainbow effect.
- Quick sunrise and sunset demos.
- Installation of Kavita to access a personal library of books from other devices on the network.
- 
## Used hardware

- Raspberry Pi 3 Model B+
- LED strip WS2812B, 32 LEDs in four modules of 8 LEDs
- Power supply 
- Cables
- microSD card

The Raspberry Pi 3B+ includes a 40-pin GPIO connector, dual Wi-Fi band and support for Python programming. 
The LED strip is connected to the GPIO18 of the Raspberry Pi.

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
2. The program controls the WS2812B LED strip through the library `rpi_ws281x`.
3. Flask serves a local web interface on port 5000.
4. From the browser you can send commands to turn on, turn off, regulate the brightness, change the color or start the available modes.
5. Two threads in Python check the time and automatically launch the sunrise at 06:45 and sunset at 19:30.
6. Kavita is installed on the same Raspberry Pi to consult books from other devices connected to the network.

## Repository structure

```text

```text
sunrise-lamp/
├── app.py
├── leds.py
├── templates/
│   └── index.html
├── README.md
└── images/
    ├── lamp.jpg
    ├── wiring.jpg
    └── web_interface.png
```
## Installation

### 1. Prepare the Raspberry Pi

1. Install Raspberry Pi OS on a microSD card.

2. Connect the Raspberry Pi to the Wi-Fi network.

3. Update the system:

```bash

Sudo apt update && sudo apt upgrade -y

```

4. Install Python and pip:

```bash

Sudo apt install python3 python3-pip -y

```
### 2. Create a virtual environment

During the installation I found that the system did not allow to install the dependencies of Python directly. I created a virtual environment to isolate the dependencies of the project:

```bash

Python3 -m venv venv

Source venv/bin/activate

```

### 3. Install dependencies

```bash

Pip install flask rpi_ws281x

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
