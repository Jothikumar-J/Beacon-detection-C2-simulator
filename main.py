from scapy.all import sniff, IP, TCP, UDP
from datetime import datetime

def packet_callback(packet):
    time = datetime.now().strftime("%H:%M:%S")

    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = "OTHER"

        if TCP in packet and packet[TCP].dport == 4444:
            protocol = "BEACON DETECTED"
        elif TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"

        size = len(packet)

        print(f"[{time}] {protocol} | {src_ip} --> {dst_ip} | Size: {size} bytes")



print("Real-Time Packet Sniffer Started...")
print("Press CTRL+C to stop\n")

sniff(prn=packet_callback, store=False)
