from log_analyzer import failed_attempts
from detection_engine import detect_intrusion

print("==============================")
print(" PYTHON INTRUSION DETECTION")
print("===============================")


print("Analyzing security logs....")
detect_intrusion(failed_attempts)