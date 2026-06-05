# What is this Tool? 
This is a three-part Cybersecurity Lab that mimics the communication lifecycle between an 
infected host and an attacker's server. 
It consists of: 
- The Beacon (beacon.py): Acts as the "infected" client. 
- The Server (server.py): Acts as the "Attacker" or Command & Control center. 
- The Network Monitor (main.py): Acts as the anomaly detection dystem that sniffs the 
network to find the secret communication.

# Use Cases 
- Malware Analysis Training: Understanding the "heartbeat" or beaconing behavior used 
by advanced persistent threats (APTs). 
- Network Security Monitoring: Learning how to identify unauthorized traffic on specific 
ports.

# How It Works 
The tool operates through a continuous loop of communication and observation: 

### A. Persistent Communication 
The beacon.py script attempts to connect to 127.0.0.1 on port 4444 every 10 seconds. It sends 
a "HEARTBEAT" message to signal that the host is still active. If the server is offline, the script 
is designed to catch the error and keep trying, mimicking real-world malware persistence. 

### B. Command & Control Reception 
The server.py script binds to port 4444 and waits for incoming connections. When it receives 
a heartbeat, it logs the sender's IP and the message content, simulating an attacker receiving 
confirmation from a compromised machine. 
 
### C. Signature-Based Detection 
The main.py script acts as the security layer. It puts the network interface into a monitoring 
state to "sniff" every packet passing through. 
- Logic: It specifically looks for TCP packets where the destination port is 4444. 
- Alerting: When it sees this specific signature, it labels the traffic as "BEACON 
DETECTED" in the console output.
