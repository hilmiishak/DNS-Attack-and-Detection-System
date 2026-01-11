from scapy.all import *
import requests
import os
from dotenv import load_dotenv
import time

# Load Environment Variables (Securely!)
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Configuration
INTERFACE = "eth0" # Change to your Wifi/Ethernet interface (e.g., wlan0)

def send_telegram_alert(message):
    """Sends a notification to your Telegram App"""
    if not TELEGRAM_TOKEN or not CHAT_ID:
        print("[!] Telegram credentials not configured.")
        return

    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": f"🚨 DNS ALERT 🚨\n{message}"}
    
    try:
        requests.post(url, data=data)
        print("[*] Telegram Alert Sent.")
    except Exception as e:
        print(f"[!] Failed to send alert: {e}")

def detect_dns_spoof(packet):
    if packet.haslayer(DNSRR):
        # Extract the DNS Answer
        dns_response_ip = packet[DNSRR].rdata
        
        # LOGIC 1: Signature Based (Is this a known bad IP?)
        # In a real lab, this might be your Attacker Machine IP
        KNOWN_MALICIOUS_IP = "192.168.1.20" 
        
        if dns_response_ip == KNOWN_MALICIOUS_IP:
            alert_msg = f"Spoofing Detected!\nDomain: {packet[DNS].qd.qname.decode()}\nFake IP: {dns_response_ip}"
            print(f"\n[!!!] {alert_msg}")
            send_telegram_alert(alert_msg)

        # LOGIC 2: (Optional) Rapid Response Analysis
        # If we see two different answers for the same query ID within <1s, someone is spoofing.
        # (Simplified for portfolio code)

print(f"[*] DNS Watchdog Active. Monitoring Interface: {INTERFACE}")
print("[*] Waiting for suspicious traffic...")

try:
    sniff(iface=INTERFACE, filter="udp port 53", prn=detect_dns_spoof, store=0)
except KeyboardInterrupt:
    print("\n[*] Stopping Detection System.")