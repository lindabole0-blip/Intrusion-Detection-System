from datetime import datetime
from database import save_security_event
failed_attempts = {}

with open("security.log", "r") as file:

    for line in file: 

        line = line.strip()

        parts = [part.strip() for part in line.split(",")]

        #Ignore incorrectly formatted lines
        if len(parts) != 3:
            print("Invalid log entry:", line)
            continue

        timestamp, ip_address, event = parts
        #save every login event
        save_security_event(timestamp, ip_address, event)

        if event == "FAILED_LOGIN":

            #Convert timestamp into a datetime object
            time = datetime.strptime(
                timestamp, 
                "%Y-%m-%d %H:%M:%S"
                )

            #Create a list for a new IP address
            if ip_address not in failed_attempts:
                failed_attempts[ip_address] = []

            #Store the failed login time
            failed_attempts[ip_address].append(time)

print("\n==== SECURITY LOG ANALYSIS ====")

for ip_address, times in failed_attempts.items():

    print(f"IP Address: {ip_address}")
    print(f"Failed Attempts: {len(times)}")
    print("----------------------------------")
    print("\nDEBUG:", failed_attempts)