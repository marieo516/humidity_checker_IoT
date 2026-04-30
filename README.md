# Humidity Checker — IoT Monitor

A Raspberry Pi-based IoT device that monitors ambient humidity and temperature in real time, with configurable alert thresholds and visual feedback via an RGB LED and LCD display.

---

## Features

- **Real-time monitoring** of temperature (°C, option to use°F with a ready-to-use variable) and humidity (%)
- **RGB LED alerts** — color-coded warnings for humidity levels
- **LCD display** — live readout of current temperature and humidity
- **Configurable thresholds** — Normal (recommended inside humidity threshold), Asthma-friendly (recommended inside humidity threshold for those who have Asthma), or custom ranges
- **Continuous loop** — automatically refreshes every 2 seconds

---

## Hardware Requirements
*Pins are customizable depending on your board and wiring.*

| Component              | Details                                        |
| ---------------------- | ---------------------------------------------- |
| Raspberry Pi           | Any model with GPIO (4 or 5 recommended)       |
| DHT11 Sensor           | Connected to GPIO pin D5                       |
| RGB LED (common anode) | Red → GPIO 25, Green → GPIO 20, Blue → GPIO 21 |
| I²C LCD Display        | PCF8574 backpack, address `0x27`               |

---

## Software Requirements
*The "gpiozero" library should already be available to use on your raspberry pi.*

Install dependencies via pip: adafruit-circuitpython-dht, RPLCD
You may also need: libgpiod2

---

## Project Structure

```
.
├── main.py              # Entry point
├── config.py            # User configuration (humidity thresholds)
└── humidity_checker.py  # Sensor logic, LED control, LCD display
```

---

## Usage

Run the program from the project directory:

```bash
python3 main.py
```

On startup, you'll be prompted to choose a humidity configuration:
![Menu configurations demo.](demo_images/menu_config.png)

*"Personalisé" will prompt the user for a low and a high humidity percentage.*

| Option | Low Threshold | High Threshold |
|---|---|---|
| 1 — Normal | 30% | 60% |
| 2 — Asthme | 30% | 50% |
| 3 — Personalisé | Custom | Custom |

---

## LED Alert System

The RGB LED provides at-a-glance status:

| Color            | Meaning                                          |
| ---------------- | ------------------------------------------------ |
| ⚫ Off (no color) | Humidity is within the safe/chosen range         |
| 🟠 Orange        | Humidity is over/under the limit (within 10%)    |
| 🔴 Red           | Humidity is outside the threshold by 10% or more |

The LCD will also display a status label:

- `BAS` — humidity low
- `HAUT` — humidity high
- `TROP BAS` — humidity critically low
- `TROP HAUT` — humidity critically high

---

## Configuration Details

Thresholds define the **safe zone** for humidity. Here's how alerts are triggered:

```
|--- TROP BAS ---|--- BAS ---|--- SAFE ---|--- HAUT ---|--- TROP HAUT ---|
              low-10%       low%        high%       high+10%
```

---
## Demo

**High humidity** values are currently being read :
![Demo of high humidity warning.](demo_images/orange_warning.jpg)

**Over the threshold by 10%** high humidity values are currently being read :
![Demo of too high humidity warning.](demo_images/red_warning.jpg)

**Safe humidity** values are currently being read :
![Demo of normal humidity values display.](demo_images/normal_humidity.jpg)

**No values** are currently being read :
![Demo of no values display.](demo_images/no_values.jpg)


___
## Demo Video
[Watch the demo video to see the warnings change in real time.](demo_images/changing_warnings.mov)
