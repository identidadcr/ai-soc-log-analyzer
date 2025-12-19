from collections import Counter

with open("auth.log", "r") as file:
    logs = file.readlines()

ips = []

for line in logs:
    if "Failed login" in line:
        parts = line.split()
        ip = parts[-1]
        ips.append(ip)

counter = Counter(ips)

for ip, attempts in counter.items():
    print(f"IP {ip} failed {attempts} times")

    if attempts >= 2:
        print("🚨 Suspicious IP detected:", ip)
