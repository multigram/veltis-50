# Veltis 50 — Open-Source Host Tools, WebSerial Workbench & CAN-FD Protocol

**Veltis 50** is a compact solid Ø50.0 mm 4-layer CAN-FD Field-Oriented Control (FOC) brushless motor driver designed for 5010/50xx robotic joints (`STM32G431CBT6 @ 170 MHz`, `6× onsemi NTMFS5C670NLT1G 60 V / 5.1 mΩ`, `TI LMR51610 65 V Buck`, `MT6701 14-bit magnetic encoder`, `SIT1044T/3 5 Mbps CAN-FD`).

> **Hardware Status (Dec 2026)**: Rev1.3 prototypes (`SHA256=3ae7ae40`, 123 populated parts, 363 vias) are currently in fabrication at JLCPCB. Physical bench oscilloscope waveforms and IR thermal closure will be published here and at [aihwlab.com/veltis/](https://aihwlab.com/veltis/) prior to our planned Crowd Supply launch.

## What Is Public Right Now (MIT License)
- **`workbench/index.html`** — Zero-install Chrome/Edge WebSerial FOC Workbench (`921600 bps` ASCII CLI + 8-channel `JustFloat` 36 B/pkt oscilloscope + built-in offline `5010-260KV` motor physics simulator). Live hosted demo: [aihwlab.com/workbench/](https://aihwlab.com/workbench/)
- **`docs/llms.txt`** — Canonical Rev1.3 CAN-FD MIT frame bit-packing, UART CLI commands, and fault bitmask spec (`https://aihwlab.com/veltis/llms.txt`).
- **`examples/canfd_mit_demo.py`** — Minimal `python-can` SocketCAN 5 Mbps CAN-FD MIT torque/impedance control script.
- **`examples/uart_cli_demo.py`** — Minimal `pyserial` 921600 bps single-axis bring-up script.

## Planned Open-Source Hardware & Firmware Release
- **Hardware (`CERN-OHL-S v2`)**: Full KiCad schematics, 4-layer PCB layout, BOM, and 3D STEP files will be published to this repository concurrently with the Crowd Supply pre-launch page (target Q1 2027 after Rev1.3 bench verification).
- **STM32G4 Firmware (`MIT`)**: 20 kHz SVPWM FOC firmware with 128-point encoder LUT calibration, Luenberger/Flux shadow observers, and `I²t` protection will be published alongside the hardware files.

## Links
- Product specs & launch waitlist: https://aihwlab.com/veltis/
- Live WebSerial Workbench (offline sim): https://aihwlab.com/workbench/
- Pre-fab physics & Ngspice verification report (Rev1.1 -> Rev1.3): https://aihwlab.com/sample-report/
