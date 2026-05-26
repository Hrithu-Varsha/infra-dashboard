# Infrastructure Dashboard

A live infrastructure monitoring dashboard built with Python Flask.

## What it does
- Displays real-time CPU, RAM and disk usage with colour-coded warnings
- Updates automatically every 5 seconds
- Scans the local network and lists all active devices with hostnames
- Clean dark-themed web interface accessible from any browser

## Technologies used
- Python 3
- `Flask` — web framework to serve the dashboard
- `psutil` — for reading live system stats
- `socket` — for network device scanning
- HTML & CSS — for the dashboard interface

## How to run it

1. Make sure Python 3 is installed
2. Install required libraries:pip install flask psutil
3. Clone this repo:git clone https://github.com/Hrithu-Varsha/infra-dashboard.git
4. Run the app:python app.py
5. Open your browser and go to:http://127.0.0.1:5000