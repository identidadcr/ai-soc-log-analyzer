with open("auth.log", "r") as file:
    logs = file.readlines()

failed = [line for line in logs if "Failed login" in line]

print("Total failed login attempts:", len(failed))

if len(failed) >= 2:
    print("⚠️ Possible brute-force attack detected")
