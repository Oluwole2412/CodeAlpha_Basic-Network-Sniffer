# CodeAlpha Basic Network Sniffer

A beginner-friendly network sniffer built in Python as part of my **CodeAlpha Cyber Security Internship (Task 1)**.

It captures live network packets on my own computer and shows how data flows through the network.

## What it shows for each packet
- Source IP address
- Destination IP address
- Protocol (TCP, UDP or ICMP)
- Source and destination ports
- A short preview of the payload (the data carried by the packet)

## Tools used
- Python 3
- [Scapy](https://scapy.net/) (packet capture library)
- Npcap (needed on Windows)

## How to run it (Windows)
1. Install [Python](https://www.python.org/) (tick "Add Python to PATH").
2. Install [Npcap](https://npcap.com/).
3. Open Command Prompt **as Administrator** and install Scapy:
   ```
   pip install scapy
   ```
4. Go to the folder containing the file and run:
   ```
   python sniffer.py
   ```
5. Open a website in your browser so there is traffic to capture. The program stops after 20 packets.

## What I learned
- Data travels across a network in small units called packets.
- Every packet carries a source IP, a destination IP, a protocol and ports (for example, port 443 is used for HTTPS).
- UDP and TCP are different ways of delivering data.
- Most payloads look like unreadable data because HTTPS encrypts them. A sniffer shows who is talking to whom, but encryption keeps the content private.

## Disclaimer
This tool is for learning only. Only capture traffic on networks you own or have permission to monitor.

## Author
Built by Oluwole Ayobami, CodeAlpha Cyber Security Intern.
