# DNS Resolution System

A simple DNS resolution system with a UDP server and client that processes DNS queries from PCAP files.

## Prerequisites

- Python 3.x
- Scapy library
- A PCAP file containing DNS queries

### Installing Requirements

```bash
pip install scapy
```

## File Structure

- `server.py` - DNS resolution server
- `dns_client.py` - Client that reads PCAP files and sends DNS queries
- `8.pcap` - Sample PCAP file with DNS queries

## How to Run

1. **Start the Server**
   Open a terminal and run:
   ```bash
   python server.py
   ```
   The server will start listening on port 9999.

2. **Run the Client**
   Open another terminal and run:
   ```bash
   python dns_client.py
   ```
   
   Note: Make sure to update the PCAP file path in dns_client.py if needed:
   ```python
   run_client("path/to/your/file.pcap")
   ```

## How it Works

### Server (`server.py`)
1. Initializes with an IP pool (192.168.1.1 to 192.168.1.15)
2. Implements time-based routing rules:
   - Morning (4:00-11:59): Uses IPs 192.168.1.1-5
   - Afternoon (12:00-19:59): Uses IPs 192.168.1.6-10
   - Night (20:00-3:59): Uses IPs 192.168.1.11-15
3. For each request:
   - Receives message in format "header|domain"
   - Extracts hour and session ID from header
   - Determines time period (morning/afternoon/night)
   - Applies routing rules to select IP
   - Sends resolved IP back to client

### Client (`dns_client.py`)
1. Reads DNS queries from PCAP file
2. For each DNS query:
   - Creates custom header with timestamp and session ID
   - Extracts domain name
   - Sends "header|domain" to server
   - Receives resolved IP
3. Generates final report showing:
   - Custom Headers
   - Domain Names
   - Resolved IPs

### Message Format
- Client to Server: `HHMMSSID|domain`
  - HH: Hour
  - MM: Minutes
  - SS: Seconds
  - ID: Session ID
  - domain: Domain name from DNS query
- Server to Client: `192.168.1.X`

## Output

The client will display:
- Individual DNS query messages (as they are sent)
- Final report showing:
  - Custom Headers
  - Domain Names
  - Resolved IPs
## Team Members
23110259- P.Manohar
23110319- S.Raj Kamal
