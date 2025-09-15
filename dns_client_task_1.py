import socket
import datetime
from scapy.all import rdpcap, DNS, DNSQR

SERVER_IP = "127.0.0.1"
SERVER_PORT = 9999

def build_custom_header(pkt, counter):
    # Convert pkt.time to a float before using fromtimestamp()
    dt = datetime.datetime.fromtimestamp(float(pkt.time))
    hh, mm, ss = dt.strftime("%H"), dt.strftime("%M"), dt.strftime("%S")
    custom_id = f"{counter:02d}"
    return f"{hh}{mm}{ss}{custom_id}"
def run_client(pcap_file):
    packets = rdpcap(pcap_file)
    dns_counter = 0

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    report = []

    for pkt in packets:
        if pkt.haslayer(DNS) and pkt[DNS].qr == 0 and not pkt[DNSQR].qname.decode().endswith(".local."):
            dns_counter += 1
            header = build_custom_header(pkt, dns_counter)
            domain = pkt[DNSQR].qname.decode()

            message = f"{header}|{domain}"
            sock.sendto(message.encode(), (SERVER_IP, SERVER_PORT))
            print(f"[Client] Sent → {message}")

            # Wait for server's response (resolved IP)
            resolved_ip, _ = sock.recvfrom(1024)
            resolved_ip = resolved_ip.decode()

            report.append({
                "Custom Header": header,
                "Domain": domain,
                "Resolved IP": resolved_ip
            })

    sock.close()

    # Print final report
    print("\nFinal DNS Resolution Report:\n")
    print(f"{'Custom Header':<12} {'Domain':<30} {'Resolved IP'}")
    for row in report:
        print(f"{row['Custom Header']:<12} {row['Domain']:<30} {row['Resolved IP']}")

if __name__ == "__main__":
    run_client(r"c:\Users\rajkamal\OneDrive - iitgn.ac.in\Desktop\cn\8.pcap")