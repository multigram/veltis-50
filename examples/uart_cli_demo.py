"""Minimal Veltis 50 921600 bps UART CLI bring-up script (pyserial)."""
import time
import serial


if __name__ == "__main__":
    with serial.Serial("COM5", 921600, timeout=0.2) as ser:
        for cmd in ["status", "mode vel", "set vel 12.0"]:
            ser.write((cmd + "\n").encode())
            time.sleep(0.05)
            print(ser.read_all().decode(errors="ignore"))
        time.sleep(2.0)
        ser.write(b"s\n")  # Emergency stop
