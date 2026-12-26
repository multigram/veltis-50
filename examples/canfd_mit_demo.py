"""Minimal Veltis 50 5 Mbps CAN-FD MIT impedance control example (python-can)."""
import struct
import time
import can


def f2u(x: float, xmin: float, xmax: float, bits: int) -> int:
    x = max(xmin, min(xmax, x))
    return int(((x - xmin) / (xmax - xmin)) * ((1 << bits) - 1) + 0.5)


def pack_mit(p: float, v: float, kp: float, kd: float, t: float,
             p_max=12.5, v_max=45.0, kp_max=50.0, kd_max=2.0, t_max=2.0) -> bytes:
    pi = f2u(p, -p_max, p_max, 16)
    vi = f2u(v, -v_max, v_max, 12)
    kpi = f2u(kp, 0.0, kp_max, 12)
    kdi = f2u(kd, 0.0, kd_max, 12)
    ti = f2u(t, -t_max, t_max, 12)
    return struct.pack(
        ">HHHH",
        pi,
        (vi << 4) | (kpi >> 8),
        ((kpi & 0xFF) << 8) | (kdi >> 4),
        ((kdi & 0x0F) << 12) | ti,
    )


if __name__ == "__main__":
    bus = can.interface.Bus(interface="socketcan", channel="can0", fd=True)
    node_id = 1
    bus.send(can.Message(arbitration_id=0x100 + node_id, data=b"\xff" * 7 + b"\xfc", is_extended_id=False, is_fd=True, bitrate_switch=True))
    try:
        for _ in range(200):
            payload = pack_mit(p=1.57, v=0.0, kp=8.0, kd=0.25, t=0.0)
            bus.send(can.Message(arbitration_id=0x100 + node_id, data=payload, is_extended_id=False, is_fd=True, bitrate_switch=True))
            bus.recv(timeout=0.02)
            time.sleep(0.01)
    finally:
        bus.send(can.Message(arbitration_id=0x100 + node_id, data=b"\xff" * 7 + b"\xfd", is_extended_id=False, is_fd=True, bitrate_switch=True))
