"""
CodeAlpha Task 1: Basic Network Sniffer
Captures packets on your own machine and prints source/destination IPs,
protocol, ports and a short preview of the payload.

Run from a terminal opened as Administrator (Windows needs Npcap installed).
Only use this on networks you own or have permission to monitor.
"""

from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw

PROTOCOLS = {1: "ICMP", 6: "TCP", 17: "UDP"}
packet_count = 0


def show_packet(packet):
    """Called by scapy for every captured packet."""
    global packet_count

    # Only handle IP packets (skip things like ARP)
    if IP not in packet:
        return

    packet_count += 1
    src_ip = packet[IP].src
    dst_ip = packet[IP].dst
    proto_name = PROTOCOLS.get(packet[IP].proto, f"Other({packet[IP].proto})")

    print(f"\n--- Packet #{packet_count} ---")
    print(f"Source IP      : {src_ip}")
    print(f"Destination IP : {dst_ip}")
    print(f"Protocol       : {proto_name}")

    # Ports exist only for TCP and UDP
    if TCP in packet:
        print(f"Source Port    : {packet[TCP].sport}")
        print(f"Dest Port      : {packet[TCP].dport}")
        print(f"TCP Flags      : {packet[TCP].flags}")
    elif UDP in packet:
        print(f"Source Port    : {packet[UDP].sport}")
        print(f"Dest Port      : {packet[UDP].dport}")
    elif ICMP in packet:
        print(f"ICMP Type      : {packet[ICMP].type}")

    # Payload = the actual data carried by the packet (if any)
    if Raw in packet:
        payload = bytes(packet[Raw].load)[:60]
        print(f"Payload (first 60 bytes): {payload}")
    else:
        print("Payload        : (none)")


def main():
    print("Sniffer started. Capturing 20 packets... (Ctrl+C to stop early)")
    # count=20 stops automatically; store=False saves memory on low-spec PCs
    sniff(prn=show_packet, count=20, store=False)
    print("\nDone. Captured", packet_count, "IP packets.")


if __name__ == "__main__":
    main()
