import sqlite3

connection = sqlite3.connect("ids_database.db")
cursor = connection.cursor()

try:
    #Display security events

    cursor.execute("""
        SELECT *
        FROM security_events
        ORDER BY id DESC
    """)

    events = cursor.fetchall()
    print ("\n====== RECORDED SECURITY EVENTS =========")

    if events:
        for event in events:
            print(
                f"ID: {event[0]} | "
                f"Time: {event[1]} | "
                f"IP Address: {event[2]} |"
                f"Event: {event[3]}"
            )
    else:
        print("No security events recorded yet.")

    #Display security incidents
    cursor.execute("""
        SELECT *
        FROM incidents
        ORDER BY id DESC
    """)
    incidents = cursor.fetchall()
    print("\n========= DETECTED SECURITY INCIDENTS =========")

    if incidents:
        for incident in incidents:
            print(
                f"ID: {incident[0]} | "
                f"IP Address: {incident[1]} | "
                f"Failed Attempts: {incident[2]} | "
                f"Threat Level: {incident[3]} | "
                f"Detection Time: {incident[4]}"
            )
    else:
        print("No incidents recorded yet.")
except sqlite3.Error as error:
    print("Database error:", error)

finally:
    connection.close()