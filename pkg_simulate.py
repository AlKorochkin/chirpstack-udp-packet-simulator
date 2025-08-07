import json
import socket
import struct
from datetime import datetime, timezone

# Define constants based on Semtech UDP protocol
PUSH_DATA = 0x00


def create_push_data_packet(protocol_version, random_token, gateway_mac, payload_dict):
    """
    Create a Semtech UDP PUSH_DATA packet binary
    """
    payload_json = json.dumps(payload_dict).encode("utf-8")
    header = (
        struct.pack("<BHB", protocol_version, random_token, PUSH_DATA) + gateway_mac
    )
    return header + payload_json


def send_udp_packet(ip, port, packet_bytes):
    """
    Sends a UDP packet to the given IP and port
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.sendto(packet_bytes, (ip, port))
    sock.close()


if __name__ == "__main__":
    protocol_version = 2
    random_token = 12345
    # Gateway MAC address (8 bytes)
    gateway_mac = bytes([0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08])

    payload = {
        "stat": {
            "time": datetime.strftime(
                datetime.now(tz=timezone.utc), "%Y-%m-%d %H:%M:%S %Z"
            ),
            "lati": 56.812729,
            "long": 61.325927,
            "alti": 10,
            "rxnb": 10,
            "rxok": 8,
            "txnb": 5,
            "dwnb": 2,
        },
        "rxpk": [
            {
                "time": datetime.now(tz=timezone.utc).isoformat(),
                "tmst": 12345678,
                "chan": 0,
                "rfch": 1,
                "freq": 868.1,
                "stat": 1,  # CRC_OK
                "modu": "LORA",
                "datr": "SF7BW125",
                "codr": "4/5",
                "rssi": -57,
                "lsnr": 5.5,
                "size": 32,
                "data": "QAEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQE=",
            }
        ],
    }

    udp_packet = create_push_data_packet(
        protocol_version, random_token, gateway_mac, payload
    )

    # Define ChirpStack Gateway Bridge UDP listening address and port
    chirpstack_ip = "127.0.0.1"  # Change to actual IP of ChirpStack Gateway Bridge
    chirpstack_port = 1700  # Default Semtech UDP port

    send_udp_packet(chirpstack_ip, chirpstack_port, udp_packet)

    print("Packet sent to ChirpStack Gateway Bridge.")
