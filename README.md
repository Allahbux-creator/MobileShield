\# MobileShield – Windows Security Monitoring System



\*\*MobileShield\*\* is a Python Flask-based cybersecurity project designed to monitor Windows security configurations and provide useful security information through an interactive web dashboard.



The project focuses on Windows Defender monitoring, firewall status, live Wi-Fi monitoring, Wi-Fi security analysis, and privacy permission awareness.



\## Features



\### 1. Windows Security Monitoring

\- Retrieves Microsoft Defender status.

\- Checks antivirus protection.

\- Monitors real-time protection.

\- Checks antispyware and antimalware service status.



\### 2. Windows Firewall Monitoring

\- Checks Domain firewall profile.

\- Checks Private firewall profile.

\- Checks Public firewall profile.

\- Displays firewall enabled/disabled status.



\### 3. Live Windows Wi-Fi Monitoring

\- Automatically detects the connected Wi-Fi network.

\- Retrieves network SSID.

\- Displays signal strength.

\- Detects authentication type.

\- Shows connection status and last updated time.



\### 4. Wi-Fi Security Analyzer

\- Allows users to review Wi-Fi security types.

\- Provides basic wireless security awareness.



\### 5. Privacy Permission Analyzer

\- Provides a dashboard for application permission and privacy risk awareness.



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Backend development |

| Flask | REST API development |

| Flask-CORS | Cross-origin communication |

| HTML | Dashboard structure |

| CSS | Dashboard styling |

| JavaScript | Frontend functionality |

| PowerShell | Windows security information |

| Netsh | Wi-Fi monitoring |



\## Project Structure



```text

MobileShield/

│

├── backend/

│   └── app.py

│

├── dashboard/

│   ├── index.html

│   └── index\_backup.html

│

├── requirements.txt

├── README.md

└── .gitignore

```



\## Installation and Setup



\### Requirements

\- Windows 10 or Windows 11

\- Python 3

\- pip package manager

\- Modern web browser

\- Active Wi-Fi adapter for Wi-Fi monitoring



\### 1. Clone the Repository



```bash

git clone https://github.com/Allahbux-creator/MobileShield.git

```



\### 2. Navigate to the Project Directory



```bash

cd MobileShield

```



\### 3. Install Dependencies



```bash

pip install -r requirements.txt

```



\### 4. Start the Backend



```bash

python backend/app.py

```



The backend will run at:



`http://127.0.0.1:500

