NIGHTWATCH – Intrusion Detection System

NIGHTWATCH is a Python-based Intrusion Detection System (IDS) designed to monitor, analyse and identify suspicious login activities. It detects potential brute-force attacks by analysing failed login attempts within a specified time window and records security events for further investigation.

The project provides a graphical security dashboard where users can monitor login activity, view detected threats, examine incident history and analyse security data.

1. Project Objectives

The main objectives of NIGHTWATCH are to:

- Monitor and record login activities.
- Identify suspicious login behaviour.
- Detect potential brute-force attacks.
- Store security events and detected incidents in a database.
- Provide a graphical interface for monitoring security activities.
- Present security information through tables, statistics and visual analytics.

2. Features

Security Event Monitoring

- Records successful and failed login events.
- Displays event timestamps and source IP addresses.
- Maintains a history of recorded security activities.

Intrusion Detection

- Detects potential brute-force attacks.
- Uses a configurable failed-login threshold.
- Analyses login attempts within a defined time window.
- Assigns a HIGH threat level to detected incidents.

Security Dashboard

The graphical dashboard provides:

- Total recorded security events.
- Total failed login attempts.
- Number of detected threats.
- Number of unique recorded IP addresses.
- A security activity monitoring panel.
- A recent incidents panel.

Threat Detection

- Displays detected security incidents.
- Shows source IP addresses.
- Displays failed attempt counts.
- Identifies threat levels and detection timestamps.
- Provides summary statistics for detected threats.

Incident History

- Displays recorded login events.
- Distinguishes successful and failed login activities.
- Shows event IDs, timestamps, IP addresses and event statuses.

Analytics

- Presents security information using graphical visualisations.
- Helps examine incident patterns and security trends.

Settings

- Provides a configuration interface for system settings.

3. Technologies Used

Technology| Purpose
Python| Main programming language
Tkinter| Graphical user interface
SQLite| Security data storage
Matplotlib| Data visualisation
SQL| Database operations
Visual Studio Code| Development environment

4. System Architecture

NIGHTWATCH follows a modular structure in which different components perform specific security operations.

1. Log Analysis: Reads and processes recorded security events.
2. Detection Engine: Analyses failed login attempts to identify suspicious behaviour.
3. Database: Stores security events and detected incidents using SQLite.
4. Graphical Interface: Displays monitoring information, detection results and analytics.

5. Intrusion Detection Logic

NIGHTWATCH currently uses a threshold-based detection approach to identify possible brute-force attacks.

The detection rule is:

- Maximum allowed failed login attempts: 4 within the monitoring window.
- Detection threshold: 5 failed login attempts.
- Monitoring window: 60 seconds.
- Threat classification: HIGH.

When an IP address records five or more failed login attempts within 60 seconds, NIGHTWATCH generates a security alert and saves the incident in the database.

Login attempts outside the specified time window are not combined to trigger the same alert.

6. Database Structure

NIGHTWATCH uses SQLite for persistent storage.

The database contains two main tables:

incidents

Stores detected security incidents.

Field| Description
id| Unique incident identifier
ip_address| Source IP address
failed_attempts| Number of failed attempts
threat_level| Classified threat level
detection_time| Time the incident was recorded

security_events

Stores individual login events, including successful and failed attempts.

Field| Description
id| Unique event identifier
event_time| Date and time of the event
ip_address| Source IP address
event_type| Type of login event

7. Project Structure

NIGHTWATCH/
│
├── database.py
├── log_analyser.py
├── detection_engine.py
├── gui.py
├── main.py
├── view_database.py
│
├── security.log
├── ids_database.db
│
├── reports/
│
└── README.md


8. Installation and Setup

Prerequisites

- Python 3.x
- Visual Studio Code or another Python IDE
- Matplotlib

  How to move IDS to your workspace

Step 1: Clone the repository

git clone https://github.com/lindabole0/NIGHTWATCH.git

Step 2: Navigate to the project directory

cd NIGHTWATCH

Step 3: Install dependencies

pip install matplotlib

Tkinter and SQLite are included with many standard Python installations. Ensure they are available in your Python environment.

Step 4: Run the application

python gui.py

The graphical interface will launch, allowing users to access the available security monitoring features.

9. Security Log Format

NIGHTWATCH processes security events recorded in a log file.

Each valid entry follows this format:

YYYY-MM-DD HH:MM:SS, IP_ADDRESS, EVENT_TYPE

Example:

2026-12-13 10:00:01, 192.168.1.20, FAILED_LOGIN
2026-12-13 10:00:05, 192.168.1.20, FAILED_LOGIN
2026-12-13 10:01:01, 192.168.1.25, SUCCESSFUL_LOGIN

Supported event types include:

- "FAILED_LOGIN"
- "SUCCESSFUL_LOGIN"

10. Limitations

- The current implementation analyses events supplied through the security log file rather than independently capturing all network traffic.
- Detection accuracy depends on the quality and completeness of recorded login events.
- The current detection engine primarily focuses on brute-force login attempts.
- Additional detection rules and security analysis capabilities can be incorporated in future versions.

11. Future Improvements

Possible future enhancements include:

- Real-time integration with network authentication logs.
- Additional threat detection algorithms.
- More advanced threat severity classification.
- IP address investigation and filtering.
- Exportable security reports.
- Improved dashboard analytics.
- User authentication and access control.
- Automated notifications when suspicious activity is detected.

12. Project Status

Development Status: In Progress

NIGHTWATCH is an educational cybersecurity project developed to demonstrate intrusion detection concepts, Python programming, database management, security event analysis and graphical user interface development.

13. Author
    BY: LINDA BOLE

Project: NIGHTWATCH – Intrusion Detection System

Category: Cybersecurity / Python Development

Purpose: Educational and practical exploration of intrusion detection and security monitoring.

---

Disclaimer: NIGHTWATCH is a learning and demonstration project. It is not intended to replace enterprise-grade intrusion detection or network security solutions.
