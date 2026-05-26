from flask import Flask, render_template, jsonify
import psutil
import socket
import subprocess
import platform
import datetime

app = Flask(__name__)

def get_size(bytes):
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes < 1024:
            return f"{bytes:.2f} {unit}"
        bytes /= 1024

def get_system_stats():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    return {
        "cpu_percent": cpu,
        "cpu_cores": psutil.cpu_count(),
        "ram_percent": ram.percent,
        "ram_used": get_size(ram.used),
        "ram_total": get_size(ram.total),
        "disk_percent": disk.percent,
        "disk_used": get_size(disk.used),
        "disk_total": get_size(disk.total),
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def ping(ip):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "1", "-w", "500", ip]
    result = subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return result.returncode == 0

def get_hostname(ip):
    try:
        return socket.gethostbyaddr(ip)[0]
    except socket.herror:
        return "Unknown"

def scan_network():
    devices = []
    for i in range(1, 20):
        ip = f"192.168.1.{i}"
        if ping(ip):
            hostname = get_hostname(ip)
            devices.append({"ip": ip, "hostname": hostname, "status": "Online"})
    return devices

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/stats')
def stats():
    return jsonify(get_system_stats())

@app.route('/api/devices')
def devices():
    return jsonify(scan_network())

if __name__ == '__main__':
    print("\n" + "="*50)
    print("  Infrastructure Dashboard - by Hrithu Varsha")
    print("  Open http://localhost:5000 in your browser")
    print("="*50 + "\n")
    app.run(debug=True)