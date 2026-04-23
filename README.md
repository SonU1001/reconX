# 🔍 ReconX

<p align="center">
⚡ Advanced Reconnaissance Automation Framework for Bug Bounty Hunting & Penetration Testing
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python)
![Security](https://img.shields.io/badge/Purpose-Bug%20Bounty%20Recon-red?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey?style=for-the-badge)
![License](https://img.shields.io/badge/License-Educational-green?style=for-the-badge)

</p>

---

# 🚀 Introduction

ReconX is a **Python-based reconnaissance automation tool** designed to help:

* Security researchers
* Bug bounty hunters
* Penetration testers
* Cybersecurity learners

gather **critical information about a target domain quickly and efficiently**.

It performs multiple reconnaissance tasks in **one automated run**, including:

* Subdomain discovery
* DNS analysis
* WHOIS lookup
* Port scanning

<img width="1920" height="936" alt="image" src="https://github.com/user-attachments/assets/03e8697d-b3e6-4efd-bf3e-4a5f0796f8da" />


All through a **clean, interactive command-line interface**.

---

# ✨ Features

* 🔎 Subdomain Enumeration *(custom wordlist support)*
* 🌐 HTTP / HTTPS status checking
* 📄 WHOIS lookup
* 📡 DNS Enumeration *(A, MX, NS, TXT records)*
* 🚪 Port scanning *(top common ports)*
* 🖥️ Beautiful CLI interface *(colorful + structured)*
* 📂 Organized output saved automatically

---

# 🖥️ Demo

*(Add a GIF here once available)*

Example:

```
assets/reconx-demo.gif
```

Example CLI output:

```
██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗██╗  ██╗
██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║╚██╗██╔╝
██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║ ╚███╔╝
██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║ ██╔██╗
██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║██╔╝ ██╗
╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚═╝  ╚═╝
```

---

# 📥 Download & Installation

Follow these steps to set up ReconX.

## Step 1 — Clone the Repository

```bash
git clone https://github.com/SonU1001/reconX.git
cd reconX
```

---

## Step 2 — Install Dependencies

Make sure **Python is installed**, then run:

```bash
pip install -r requirements.txt
```

---

## Step 3 — (Recommended) Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

---

# ⚙️ How to Use

Run the tool:

```
python main.py
```

Then enter your target domain:

```
example.com
```

ReconX will automatically start:

* Subdomain Enumeration
* WHOIS Lookup
* DNS Enumeration
* Port Scanning

---

# 📂 Output

All results are automatically saved in:

```
output/
```

Example structure:

```
output/example.com/

├── subdomains_alive.txt
├── subdomains_all.txt
├── whois.txt
├── dns_A.txt
├── dns_MX.txt
├── dns_NS.txt
├── dns_TXT.txt
└── port_scan.txt
```

Each file contains results from a **specific module**.

---

# 🧠 Custom Wordlist

Modify the subdomain wordlist anytime.

File location:

```
wordlists/subdomains.txt
```

Supported sizes:

* Small lists *(20 entries)*
* Medium lists *(1000 entries)*
* Large lists *(100,000+ entries)*

No code changes required.

---

# 📤 Save Output to File (Optional)

Save terminal output:

```
python main.py > results.txt
```

---

# 📊 Recon Flow

```
        +-------------+
        |  Input URL  |
        +------+------+
               |
     +---------+----------+
     | Subdomain Enum     |
     +---------+----------+
               |
     +---------+----------+
     | HTTP Check         |
     +---------+----------+
               |
     +---------+----------+
     | WHOIS + DNS        |
     +---------+----------+
               |
     +---------+----------+
     | Port Scan          |
     +---------+----------+
               |
        +------+------+
        |  Output     |
        +-------------+
```

---

# ⚠️ Legal Disclaimer

This tool is intended for **educational and authorized security testing only**.

* Do **NOT** use this tool on systems without permission
* The **user is responsible for any misuse**

---

# 👨‍💻 Author

**Sukhveer (SonU1001)**

GitHub:
https://github.com/SonU1001

---

# ⭐ Support

If you like this project:

⭐ Star the repository
🍴 Fork it
🔧 Improve it

---

# 🚀 Future Improvements

* CLI arguments *(threads, ports, silent mode)*
* JSON output support
* Screenshot capture
* Integration with advanced recon tools

---

# 🔥 Final Note

This version is:

* Clean ✅
* Professional ✅
* Easy to follow ✅
* Perfect for GitHub visitors ✅
* Recruiter-friendly ✅

---

⭐ If you find this project useful, **consider giving it a star!**
