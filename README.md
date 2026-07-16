# Semtech UDP Packet Sender for ChirpStack Gateway

A simple Python script that constructs and sends a **Semtech GWMP (Gateway Message Protocol)** `PUSH_DATA` packet to a ChirpStack Gateway Bridge (or any LoRaWAN gateway server that uses the Semtech UDP forwarder protocol).

Useful for testing, debugging, or simulating gateway status reports.

---

## Requirements

- Python 3.6 or later (uses only the standard library: `json`, `socket`, `struct`, `datetime`).

No external dependencies.

---

## Usage

1. **Clone or download** the script.
2. **Edit** the configuration variables in the `if __name__ == "__main__"` block:
   - `chirpstack_ip` – IP address of the target ChirpStack Gateway Bridge (default `127.0.0.1`).
   - `chirpstack_port` – UDP port (default `1700`, the standard Semtech port).
   - `gateway_mac` – 8‑byte gateway EUI (change the example bytes).
   - `payload` – the JSON payload containing `stat` and `rxpk` fields (follows the Semtech packet format).
3. **Run** the script:
   ```bash
   python3 send_semtech_udp.py
