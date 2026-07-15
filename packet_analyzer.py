"""
PRODIGY_CS_05 - Network Packet Analyzer
------------------------------------------
A simple packet sniffer that captures live network packets and
displays relevant information: source/destination IP addresses,
protocol, and a preview of the payload data.

IMPORTANT - ETHICAL USE NOTICE:
This tool is intended STRICTLY for educational purposes on networks
you own or have explicit permission to monitor (e.g. your own home
network, a lab/VM environment). Capturing network traffic on
networks you do not own or without authorization is illegal in most
jurisdictions and a violation of computer misuse laws.

Requirements:
- Python package: scapy   (pip install scapy)
- Must be run with administrator/root privileges to capture packets
  - Windows: also requires Npcap (https://npcap.com) to be installed
  - Linux/Mac: run with `sudo python packet_analyzer.py`

Author: nitesh kumar sahu
"""

from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw, conf
from datetime import datetime


PROTOCOL_MAP = {
    1: "ICMP",
    6: "TCP",
    17: "UDP",
}


def process_packet(packet):
    """Callback function executed for every captured packet."""
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto_num = packet[IP].proto
        proto_name = PROTOCOL_MAP.get(proto_num, f"Other ({proto_num})")

        timestamp = datetime.now().strftime("%H:%M:%S")

        print(f"\n[{timestamp}] {proto_name} Packet")
        print(f"  Source IP      : {src_ip}")
        print(f"  Destination IP : {dst_ip}")

        # Show port info if TCP or UDP
        if TCP in packet:
            print(f"  Source Port    : {packet[TCP].sport}")
            print(f"  Destination Port: {packet[TCP].dport}")
        elif UDP in packet:
            print(f"  Source Port    : {packet[UDP].sport}")
            print(f"  Destination Port: {packet[UDP].dport}")

        # Show a short preview of the payload, if present
        if Raw in packet:
            payload = packet[Raw].load
            try:
                preview = payload[:50].decode('utf-8', errors='replace')
            except Exception:
                preview = str(payload[:50])
            print(f"  Payload Preview: {preview}")

        print("-" * 50)


def main():
    print("=" * 55)
    print("        NETWORK PACKET ANALYZER (Educational Use)")
    print("=" * 55)
    print("\n⚠️  Only run this on networks you own or are authorized")
    print("    to monitor. Unauthorized packet capture is illegal.\n")

    try:
        # List available interfaces so the user can pick the right one
        print("Available network interfaces:\n")
        conf.ifaces.show()

        iface_input = input(
            "\nEnter the interface NAME to sniff on (copy from the 'Name' column above,\n"
            "e.g. 'Realtek RTL8821CE 802.11ac PCIe Adapter'), or leave blank for default: "
        ).strip()

        count_input = input("Number of packets to capture (blank = unlimited, Ctrl+C to stop): ").strip()
        count = int(count_input) if count_input else 0

        print("\nStarting capture... (Press Ctrl+C to stop)\n")

        if iface_input:
            sniff(iface=iface_input, prn=process_packet, count=count, store=False)
        else:
            sniff(prn=process_packet, count=count, store=False)

    except PermissionError:
        print("\nERROR: Permission denied. Try running this script as")
        print("Administrator (Windows) or with 'sudo' (Linux/Mac).")
    except KeyboardInterrupt:
        print("\n\nCapture stopped by user. Goodbye!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Make sure Npcap (Windows) or the appropriate packet")
        print("capture driver is installed, and that you have the")
        print("necessary permissions to capture packets.")


if __name__ == "__main__":
    main()