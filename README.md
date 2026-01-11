# 🛡️ DNS Spoofing Attack & Detection System

A cybersecurity research project demonstrating Network Forensics and Intrusion Detection capabilities. This project consists of a Python-based attack script (using Scapy) to simulate DNS cache poisoning and a real-time detection engine that alerts administrators via Telegram when anomalies are detected.

## 📌 Project Overview

* **Duration:** Mar 2024 – Aug 2024
* **Domain:** Network Security / Ethical Hacking
* **Tech Stack:** Python, Scapy, Wireshark, Linux, Telegram API

## 🚀 Key Features

### ⚔️ Offensive (Lab Simulation)
* **ARP & DNS Spoofing:** Intercepts traffic and redirects target domain queries to a malicious IP using packet manipulation.
* **Scapy Integration:** Custom-crafted packets to bypass basic validation.

### 🛡️ Defensive (Detection System)
* **Real-Time Sniffing:** Monitors network traffic for DNS Response packets.
* **Signature & Anomaly Detection:** Identifies mismatched IP responses and known malicious signatures.
* **Instant Alerting:** Integrated with **Telegram API** to send push notifications <1s after detection.

## 📊 Performance Metrics
* **Detection Accuracy:** 95% in controlled 50-test validation.
* **Response Time:** <1s average latency for alert generation.
* **False Negatives:** 0 detected during final validation phase.

## ⚙️ Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yourusername/DNS-Defense-System.git](https://github.com/yourusername/DNS-Defense-System.git)
   cd DNS-Defense-System
2. **Install dependencies:**
    pip install -r requirements.txt
3. **Configure Environment: Create a .env file with your Telegram credentials**
    TELEGRAM_BOT_TOKEN=your_token
    TELEGRAM_CHAT_ID=your_id