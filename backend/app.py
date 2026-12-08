
from flask import Flask, jsonify
from flask_cors import CORS
from datetime import datetime
import subprocess
import platform
import re

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "project": "MobileShield",
        "message": "MobileShield Backend is Running!",
        "status": "Online"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "Healthy",
        "project": "MobileShield",
        "time": datetime.now().isoformat()
    })


@app.route("/api/dashboard")
def dashboard():
    return jsonify({
        "project": "MobileShield",
        "backend": "Online",
        "android_device": "Not Connected",
        "monitoring": "Ready",
        "last_updated": datetime.now().isoformat()
    })


@app.route("/api/wifi")
def wifi_info():

    if platform.system() != "Windows":
        return jsonify({
            "status": "Unsupported",
            "message": "This feature currently supports Windows only."
        }), 400

    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True,
            text=True,
            timeout=10,
            check=True
        )

        output = result.stdout

        def get_value(label):
            pattern = rf"^\s*{label}\s*:\s*(.*?)\s*$"
            match = re.search(
                pattern,
                output,
                re.IGNORECASE | re.MULTILINE
            )
            return match.group(1).strip() if match else None

        state = get_value("State")
        ssid = get_value("SSID")
        authentication = get_value("Authentication")
        signal = get_value("Signal")

        connected = (
            state is not None
            and state.lower() == "connected"
        )

        return jsonify({
            "project": "MobileShield",
            "status": "Connected" if connected else "Disconnected",
            "ssid": ssid if connected else None,
            "authentication": authentication if connected else None,
            "signal": signal if connected else None,
            "interface": get_value("Name"),
            "last_updated": datetime.now().isoformat()
        })

    except subprocess.TimeoutExpired:
        return jsonify({
            "status": "Error",
            "message": "Wi-Fi information request timed out."
        }), 500

    except FileNotFoundError:
        return jsonify({
            "status": "Error",
            "message": "Windows netsh command was not found."
        }), 500

    except Exception as error:
        return jsonify({
            "status": "Error",
            "message": str(error)
        }), 500


@app.route("/api/windows-security")
def windows_security():

    if platform.system() != "Windows":
        return jsonify({
            "status": "Unsupported",
            "message": "Windows only feature"
        }), 400

    try:
        defender_command = [
            "powershell",
            "-NoProfile",
            "-Command",
            "Get-MpComputerStatus | ConvertTo-Json -Compress"
        ]

        firewall_command = [
            "powershell",
            "-NoProfile",
            "-Command",
            "Get-NetFirewallProfile | Select-Object Name, Enabled | ConvertTo-Json -Compress"
        ]

        defender_result = subprocess.run(
            defender_command,
            capture_output=True,
            text=True,
            timeout=20,
            check=True
        )

        firewall_result = subprocess.run(
            firewall_command,
            capture_output=True,
            text=True,
            timeout=20,
            check=True
        )

        import json

        defender = json.loads(defender_result.stdout)
        firewall = json.loads(firewall_result.stdout)

        if isinstance(firewall, dict):
            firewall = [firewall]

        return jsonify({
            "project": "MobileShield",
            "status": "Success",
            "defender": {
                "antivirus": defender.get("AntivirusEnabled"),
                "real_time_protection": defender.get("RealTimeProtectionEnabled"),
                "antispyware": defender.get("AntispywareEnabled"),
                "antimalware_service": defender.get("AMServiceEnabled")
            },
            "firewall": firewall,
            "last_updated": datetime.now().isoformat()
        })

    except subprocess.TimeoutExpired:
        return jsonify({
            "status": "Error",
            "message": "Windows security check timed out"
        }), 500

    except Exception as error:
        return jsonify({
            "status": "Error",
            "message": str(error)
        }), 500

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
