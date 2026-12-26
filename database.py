import sqlite3

def create_database():
    connection = sqlite3.connect("ids_database.db")
    cursor = connection.cursor()
#store detected security incidents
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip_address TEXT NOT NULL,
            failed_attempts INTEGER NOT NULL,
            threat_level TEXT NOT NULL,
            detection_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    #store every recorded security event
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS security_events(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        event_time TEXT NOT NULL,
        ip_address TEXT NOT NULL,
        event_type TEXT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS
        idx_unique_security_event
        ON security_events(event_time, ip_address, event_type)
    """)

    connection.commit()
    connection.close()

    print("Security database created succesfully!")

def save_incident(ip_address, failed_attempts, threat_level):

    connection = sqlite3.connect("ids_database.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO incidents (ip_address, failed_attempts, threat_level)
        VALUES (?, ?, ?)
    """, (ip_address, failed_attempts, threat_level))

    connection.commit()
    connection.close()

    print(f"Incident saved for {ip_address}")

    #save individual login events
def save_security_event(event_time, ip_address, event_type):
    connection = sqlite3.connect("ids_database.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO security_events
        (event_time, ip_address, event_type)
        VALUES (?, ?, ?)
    """, (event_time, ip_address, event_type))

    connection.commit()
    connection.close()

    print(f"Security event recorded: {ip_address} - {event_type}")

create_database()