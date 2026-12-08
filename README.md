\# MobileShield – Windows Security Monitoring System



\*\*MobileShield\*\* is a Python Flask-based cybersecurity project designed to monitor Windows security configurations and provide useful security information through an interactive web dashboard.



The project focuses on Windows Defender monitoring, Windows Firewall status, live Wi-Fi monitoring, Wi-Fi security awareness, and privacy permission awareness.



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

\- Detects the connected Wi-Fi network.

\- Retrieves network SSID.

\- Displays signal strength.

\- Detects authentication type.

\- Shows connection status and last updated time.



\### 4. Wi-Fi Security Analyzer

\- Provides basic Wi-Fi security information.

\- Supports wireless security awareness.



\### 5. Privacy Permission Analyzer

\- Provides application permission and privacy risk awareness through the dashboard.

\- Does not perform a complete operating-system permission audit.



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

├── backend/

│   └── app.py

├── dashboard/

│   ├── index.html

│   └── index\_backup.html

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



`http://127.0.0.1:5000`



\### 5. Open the Dashboard



Open `dashboard/index.html` in a modern web browser while the backend is running.



\## API Endpoints



| Endpoint | Description |

|---|---|

| `/` | Backend status |

| `/health` | Backend health check |

| `/api/dashboard` | Project dashboard status |

| `/api/wifi` | Live Windows Wi-Fi information |

| `/api/windows-security` | Windows Defender and Firewall information |



\## Limitations



\- Currently designed for Windows systems.

\- Android device monitoring is not implemented in the current version.

\- The Privacy Permission Analyzer provides awareness information rather than a complete OS-level permission audit.

\- Wi-Fi monitoring requires an available Windows Wi-Fi interface.

\- Windows security information depends on the availability of the relevant Windows PowerShell commands and services.



\## Future Enhancements



\- Android device security monitoring.

\- Advanced application permission auditing.

\- More detailed wireless security analysis.

\- Additional security monitoring and reporting features.



\## Security Notice



\- The backend currently runs locally on `127.0.0.1`.

\- Do not expose the development server to public networks.

\- Use the project for educational and authorized security monitoring purposes.



\## Author



\*\*Allah Bux\*\*  

BS Cybersecurity Student  

GitHub: https://github.com/Allahbux-creator



---



\*\*Project Version:\*\* 1.0  

\*\*Status:\*\* Windows Monitoring Features Implemented

