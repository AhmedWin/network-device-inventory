import socket
import subprocess
import csv
from datetime import datetime

def ping(host):
    try:
        subprocess.check_output(["ping", "-n", "1", host])
        return "Online"
    except:
        return "Offline"

def resolve_dns(ip):
    try:
        return socket.gethostbyaddr(ip)[0]
    except:
        return "Unknown"

def generate_inventory():
    with open("devices.txt", "r") as file:
        devices = [line.strip() for line in file]

    report_name = f"reports/inventory_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    with open(report_name, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Device IP", "DNS Name", "Status"])

        for ip in devices:
            status = ping(ip)
            dns_name = resolve_dns(ip)
            writer.writerow([ip, dns_name, status])

    print(f"\nInventory report created: {report_name}")

if __name__ == "__main__":
    generate_inventory()

