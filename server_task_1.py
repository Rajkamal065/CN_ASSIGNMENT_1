import socket

IP_POOL = [
    "192.168.1.1", "192.168.1.2", "192.168.1.3", "192.168.1.4", "192.168.1.5",
    "192.168.1.6", "192.168.1.7", "192.168.1.8", "192.168.1.9", "192.168.1.10",
    "192.168.1.11", "192.168.1.12", "192.168.1.13", "192.168.1.14", "192.168.1.15"
]

ROUTING_RULES = {
    "morning": {"hash_mod": 5, "ip_pool_start": 0},
    "afternoon": {"hash_mod": 5, "ip_pool_start": 5},
    "night": {"hash_mod": 5, "ip_pool_start": 10},
}

def get_time_period(hour: int) -> str:
    if 4 <= hour <= 11:
        return "morning"
    elif 12 <= hour <= 19:
        return "afternoon"
    else:
        return "night"

def resolve_ip(custom_header: str) -> str:
    hour = int(custom_header[:2])  # HH
    session_id = int(custom_header[-2:])  # ID
    slot = get_time_period(hour)
    rule = ROUTING_RULES[slot]
    ip_index = rule["ip_pool_start"] + (session_id % rule["hash_mod"])
    return IP_POOL[ip_index]

def run_server():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("0.0.0.0", 9999))
    print("[Server] Listening on port 9999...")

    while True:
        data, addr = sock.recvfrom(1024)
        message = data.decode()
        header, domain = message.split("|")

        resolved_ip = resolve_ip(header)
        print(f"[Server] Header={header}, Domain={domain}, Resolved={resolved_ip}")

        # Send resolved IP back to client
        sock.sendto(resolved_ip.encode(), addr)

if __name__ == "__main__":
    run_server()
