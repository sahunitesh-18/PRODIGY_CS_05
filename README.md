# PRODIGY_CS_05 - Network Packet Analyzer

## 📌 Task Description
This project is **Task 5** of the Cybersecurity Internship at **Prodigy InfoTech**.

The goal is to develop a packet sniffer tool that captures and analyzes network packets in real time, displaying relevant information such as source/destination IP addresses, protocol, and payload data.

## ⚠️ Ethical Use Notice
This tool is intended **strictly for educational purposes** on networks you own or have explicit permission to monitor (e.g. your own home network). Capturing network traffic on networks you do not own or without authorization is illegal in most jurisdictions and violates computer misuse laws. This project was built and tested only on the author's own home network for learning purposes.

## 🔐 How It Works
The tool uses the **Scapy** library to capture live packets from a chosen network interface. For every packet captured, it extracts and displays:
- Source and Destination IP addresses
- Protocol (TCP / UDP / ICMP / Other)
- Source and Destination ports (for TCP/UDP)
- A short preview of the payload data (if present)

## ⚙️ Features
- Lets the user select which network interface to sniff on
- Configurable packet count (or unlimited, stoppable with Ctrl+C)
- Clean, readable console output per packet
- Identifies common protocols (TCP, UDP, ICMP) by number

## 🛠️ Requirements
- Python 3
- [Scapy](https://scapy.net/) library:
  ```
  pip install scapy
  ```
- **Windows only:** [Npcap](https://npcap.com) must be installed (with "WinPcap API-compatible Mode" enabled)
- Must be run with **Administrator/root privileges**, since packet capturing requires elevated permissions

## 🧪 Example Output
```
[18:11:18] UDP Packet
  Source IP      : 10.254.141.24
  Destination IP : 239.255.255.250
  Source Port    : 53551
  Destination Port: 1900
  Payload Preview: M-SEARCH * HTTP/1.1
Host: 239.255.255.250:1900
```
(This example shows an SSDP discovery packet - a device on the network searching for other services like smart TVs or printers.)

## 🧠 Key Concepts Learned
- How network packets are structured (Ethernet, IP, TCP/UDP layers)
- Using Scapy to capture and parse live network traffic in Python
- Understanding common protocols seen in everyday network traffic (DHCP, IGMP, SSDP, DNS, TCP/HTTPS)
- The importance of elevated privileges and drivers (Npcap) for raw packet capture on Windows
- Ethical and legal responsibilities when building network monitoring tools

## 📎 About
This task was completed as part of the **Prodigy InfoTech Cybersecurity Internship**.

---