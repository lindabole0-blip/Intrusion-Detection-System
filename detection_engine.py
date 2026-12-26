#PYTHON INTRUSION DETECTION SYSTEM
from database import save_incident
#Suspicious activity threshold
from datetime import timedelta

THRESHOLD = 5
TIME_WINDOW = timedelta(seconds=60)

def detect_intrusion (failed_attempts):

    print("\n===== INTRUSION DETECTION REPORT ======")

    threats_detected = 0

    for ip_address, times in failed_attempts.items():

        times.sort()

        suspicious = False

        for i in range(len(times)):

            start_time = times[i]
            attempts = 0 

            for j in range(i, len(times)):
                if times[j] - start_time <= TIME_WINDOW:
                    attempts += 1

                else:
                    break

            if attempts >= THRESHOLD:
                suspicious = True
                break

        if suspicious:

            print(f"\n[ALERT] POSSIBLE BRUTE-FORCE ATTACK")
            print(f"IP Address: {ip_address}")
            print(f"Failed Attempts: {attempts}")
            print("Threat Level: HIGH")

            threats_detected += 1
            save_incident(ip_address, attempts, "HIGH")

        else:

            print(f"\n[SAFE] IP Address: {ip_address}")
            print(f"Failed Attempts: {len(times)}")

    print("\n-----------------------------------------")
    print(f"Total Threats Detected: {threats_detected}")