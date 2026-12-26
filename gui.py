import tkinter as tk
from tkinter import ttk
from datetime import datetime
import sqlite3

import matplotlib
matplotlib.use("TkAgg")

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
# ==============================
# NIGHTWATCH - SECURITY DASHBOARD
# ==============================

BG = "#0B0F0E"
SIDEBAR = "#101715"
PANEL = "#151E1B"
GREEN = "#00E676"
RED = "#FF4757"
WHITE = "#F2F5F3"
MUTED = "#82918A"
BORDER = "#26332D"

root = tk.Tk()
root.title("NIGHTWATCH | Intrusion Detection System")
root.geometry("1200x760")
root.minsize(900, 600)
root.configure(bg=BG)

# ==============================
# HELPER FUNCTIONS
# ==============================

def create_label(parent, text, size=11, color=WHITE,
                 bold=False):
    return tk.Label(
        parent,
        text=text,
        bg=parent.cget("bg"),
        fg=color,
        font=("Segoe UI", size,
              "bold" if bold else "normal")
    )


def create_stat_card(parent, title, value, subtitle, color):
    card = tk.Frame(
        parent,
        bg=PANEL,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    create_label(
        card, title, 10, MUTED, True
    ).pack(anchor="w", padx=18, pady=(18, 8))

    value_label = tk.Label(
        card,
        text=value,
        bg=PANEL,
        fg=color,
        font=("Segoe UI", 27, "bold")
    )
    value_label.pack(anchor="w", padx=18)

    create_label(
        card, subtitle, 9, MUTED
    ).pack(anchor="w", padx=18, pady=(5, 18))

    return card, value_label


# ==============================
# MAIN LAYOUT
# ==============================

main_container = tk.Frame(root, bg=BG)
main_container.pack(fill="both", expand=True)

# ==============================
# SIDEBAR
# ==============================

sidebar = tk.Frame(
    main_container,
    bg=SIDEBAR,
    width=220
)

sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

brand = tk.Frame(sidebar, bg=SIDEBAR)
brand.pack(fill="x", padx=20, pady=28)

create_label(
    brand, "NIGHTWATCH", 19, GREEN, True
).pack(anchor="w")

create_label(
    brand, "SECURITY OPERATIONS", 8, MUTED, True
).pack(anchor="w", pady=4)

tk.Frame(
    sidebar, bg=BORDER, height=1
).pack(fill="x", padx=18, pady=10)

create_label(
    sidebar, "MAIN MENU", 9, MUTED, True
).pack(anchor="w", padx=22, pady=(12, 10))

content = tk.Frame(main_container, bg=BG)
content.pack(side="left", fill="both", expand=True)

page_title = tk.StringVar(value="Security Overview")


def show_page(name):
    page_title.set(name)
    page_heading.config(text=name)

    #hide all pages
    for page in pages.values():
        page.pack_forget()

    #display selected pages
    pages[name].pack(
        fill="both",
        expand=True
    )


menu_items = [
    ("▣", "Overview"),
    ("◉", "Live Monitoring"),
    ("⚠", "Threat Detection"),
    ("▤", "Incident History"),
    ("▥", "Analytics"),
    ("⚙", "Settings")
]

for symbol, name in menu_items:

    button = tk.Button(
        sidebar,
        text=f"  {symbol}    {name}",
        anchor="w",
        bg=SIDEBAR,
        fg=WHITE if name != "Overview" else GREEN,
        activebackground=PANEL,
        activeforeground=GREEN,
        relief="flat",
        bd=0,
        font=("Segoe UI", 10),
        padx=18,
        pady=13,
        cursor="hand2",
        command=lambda n=name: show_page(n)
    )

    button.pack(fill="x", padx=8, pady=2)

# Sidebar bottom status

tk.Frame(
    sidebar, bg=BORDER, height=1
).pack(fill="x", padx=18, pady=15)

create_label(
    sidebar, "SYSTEM STATUS", 9, MUTED, True
).pack(anchor="w", padx=22)

status = tk.Frame(sidebar, bg=SIDEBAR)
status.pack(anchor="w", padx=22, pady=12)

tk.Label(
    status,
    text="●",
    fg=GREEN,
    bg=SIDEBAR,
    font=("Segoe UI", 11)
).pack(side="left")

tk.Label(
    status,
    text="  SYSTEM ONLINE",
    fg=GREEN,
    bg=SIDEBAR,
    font=("Segoe UI", 9, "bold")
).pack(side="left")

# ==============================
# TOP BAR
# ==============================

topbar = tk.Frame(content, bg=BG)
topbar.pack(fill="x", padx=30, pady=(25, 15))

page_heading = tk.Label(
    topbar,
    text=page_title.get(),
    bg=BG,
    fg=WHITE,
    font=("Segoe UI", 21, "bold")
)

page_heading.pack(side="left")

time_label = tk.Label(
    topbar,
    text="",
    bg=BG,
    fg=MUTED,
    font=("Segoe UI", 9)
)

time_label.pack(side="right")


def update_clock():
    time_label.config(
        text=datetime.now().strftime("%d %b %Y  |  %H:%M:%S")
    )
    root.after(1000, update_clock)


update_clock()

#page container
page_container = tk.Frame(content, bg=BG)

page_container.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=10
)

# ==============================
# DASHBOARD CONTENT
# ==============================

dashboard = tk.Frame(page_container, bg=BG)
dashboard.pack(fill="both", expand=True)

create_label(
    dashboard,
    "Welcome to NIGHTWATCH",
    14, WHITE, True
).pack(anchor="w")

create_label(
    dashboard,
    "Monitor, analyze and detect suspicious network activity.",
    10, MUTED
).pack(anchor="w", pady=(5, 20))

# ==============================
# STATISTICS CARDS
# ==============================

stats = tk.Frame(dashboard, bg=BG)
stats.pack(fill="x", pady=5)

for column in range(4):
    stats.grid_columnconfigure(column, weight=1)

cards = [
    ("TOTAL EVENTS", " All recorded login events", GREEN),
    ("FAILED ATTEMPTS", "Failed login events", WHITE),
    ("THREATS DETECTED", "High-risk incidents", RED),
    ("MONITORED IPS", "Unique recorded IP address", GREEN)
]
card_values = {}

for index, data in enumerate(cards):
    title, subtitle, color = data

    card, value_label = create_stat_card(
        stats,
        title,
        "00",
        subtitle,
        color
    )
    card_values[title] = value_label

    card.grid(
        row=0,
        column=index,
        sticky="nsew",
        padx=5,
        pady=5
    )

# ==============================
# LOWER DASHBOARD PANELS
# ==============================

lower = tk.Frame(dashboard, bg=BG)
lower.pack(fill="both", expand=True, pady=20)

# Threat monitoring panel

monitor = tk.Frame(
    lower,
    bg=PANEL,
    highlightbackground=BORDER,
    highlightthickness=1
)

monitor.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 10)
)

create_label(
    monitor, "THREAT MONITORING", 12, WHITE, True
).pack(anchor="w", padx=18, pady=(18, 5))

create_label(
    monitor, "Security activity overview", 9, MUTED
).pack(anchor="w", padx=18)

tk.Frame(
    monitor, bg=BORDER, height=1
).pack(fill="x", padx=18, pady=15)

#container for recorded security events
monitor_events_frame = tk.Frame(
    monitor,
    bg=PANEL
)
monitor_events_frame.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

# Recent incidents panel

incidents = tk.Frame(
    lower,
    bg=PANEL,
    width=300,
    highlightbackground=BORDER,
    highlightthickness=1
)

incidents.pack(
    side="right",
    fill="both",
    padx=(10, 0)
)

incidents.pack_propagate(False)

create_label(
    incidents, "RECENT INCIDENTS", 12, WHITE, True
).pack(anchor="w", padx=18, pady=(18, 5))

create_label(
    incidents, "Latest detected threats", 9, MUTED
).pack(anchor="w", padx=18)

tk.Frame(
    incidents, bg=BORDER, height=1
).pack(fill="x", padx=18, pady=15)

recent_list = tk.Frame(
    incidents,
    bg=PANEL
)
recent_list.pack(
    fill="both",
    expand=True,
    padx=18,
    pady=8
)
#threat monitoring - live security events
def refresh_threat_monitoring():
    #remove previously displayed events
    for widget in monitor_events_frame.winfo_children():
        widget.destroy()

    connection = sqlite3.connect("ids_database.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT event_time, ip_address, event_type
        FROM security_events
        ORDER BY id DESC
        LIMIT 5
    """)
    events = cursor.fetchall()
    connection.close()

    if not events:
        create_label(
            monitor_events_frame,
            "No security events recorded yet.",
            11,
            MUTED
        ).pack(pady=20)

    else:
        for event_time, ip_address, event_type in events:
            event_row = tk.Frame(
                monitor_events_frame,
                bg=PANEL
            )
            event_row.pack(
                fill="x",
                pady=5,
                padx=5
            )

            #Determine event color
            if event_type in ("SUCCESSFUL_LOGIN", "SUCCESFUL_LOGIN"):
                event_color = GREEN
                event_status = "SUCCESSFUL LOGIN"
            else:
                event_color = RED
                event_status = "FAILED LOGIN"

            #event indicator
            tk.Label(
                event_row,
                text="⨀",
                fg=event_color,
                bg=PANEL,
                font=("Arial", 10)
            ).pack(side="left", padx=8)

            #event information
            tk.Label(
                event_row,
                text=f"{event_status} | {ip_address}",
                fg=WHITE,
                bg=PANEL,
                font=("Arial", 9, "bold")
            ).pack(side="left", padx=5)

            #event timestamp
            tk.Label(
                event_row,
                text=event_time,
                fg=MUTED,
                bg=PANEL,
                font=("Arial", 8)
            ).pack(side="right", padx=8)
    root.after(5000, refresh_threat_monitoring)

def refresh_dashboard():

    try:

        connection = sqlite3.connect("ids_database.db")
        cursor = connection.cursor()

        # Get dashboard statistics
        cursor.execute("""
            SELECT
                COUNT(*),
                COALESCE(SUM(
                    CASE WHEN event_type = 'FAILED_LOGIN'
                    THEN 1 ELSE 0 END
                ), 0),
                COUNT(DISTINCT ip_address)
            FROM security_events
        """)

        event_totals = cursor.fetchone()

        #get detected high-risk incidents
        cursor.execute("""
            SELECT COUNT(*)
            FROM incidents
            WHERE threat_level = 'HIGH'
        """)

        threat_total = cursor.fetchone()[0]

        #update dashboard cards
        card_values["TOTAL EVENTS"].config(
            text=str(event_totals[0])
        )

        card_values["FAILED ATTEMPTS"].config(
            text=str(event_totals[1])
        )

        card_values["THREATS DETECTED"].config(
            text=str(threat_total)
        )

        card_values["MONITORED IPS"].config(
            text=str(event_totals[2])
        )

        # Retrieve the five latest incidents
        cursor.execute("""
            SELECT ip_address, failed_attempts,
                   threat_level, detection_time
            FROM incidents
            ORDER BY id DESC
            LIMIT 5
        """)

        records = cursor.fetchall()

        connection.close()

        # Clear old incident entries
        for widget in recent_list.winfo_children():
            widget.destroy()

        if not records:

            tk.Label(
                recent_list,
                text="No incidents recorded.",
                bg=PANEL,
                fg=MUTED,
                font=("Segoe UI", 10)
            ).pack(pady=20)

        else:

            for ip, attempts, level, detected in records:

                tk.Label(
                    recent_list,
                    text=f"{ip}  |  {attempts} attempts",
                    bg=PANEL,
                    fg=WHITE,
                    font=("Segoe UI", 9, "bold"),
                    anchor="w"
                ).pack(fill="x", pady=(8, 2))

                tk.Label(
                    recent_list,
                    text=f"{level}  •  {detected}",
                    bg=PANEL,
                    fg=RED if level == "HIGH" else GREEN,
                    font=("Segoe UI", 8),
                    anchor="w"
                ).pack(fill="x", pady=(0, 5))

    except sqlite3.Error as error:

        print("Database error:", error)

    # Refresh dashboard every five seconds
    root.after(5000, refresh_dashboard)
# OTHER APPLICATION TABLES

pages ={
    "Overview": dashboard
}

page_descriptions = {
    "Live Monitoring": "Monitoring incoming security events in real time.",
    "Threat Detection": "Investigate suspicious IP addresses and detected threats.",
    "Incident History": "Review previously recorded security incidents.",
    "Analytics": "Analyze security activity and threat trends.",
    "Settings": "Configure NIGHTWATCH monitoring preferences."
}

for name, description in page_descriptions.items():
    page = tk.Frame(
        page_container,
        bg=BG
    )
    tk.Label(
        page,
        text=name.upper(),
        bg=BG,
        fg=WHITE,
        font=("Segoe UI", 20, "bold")
    ).pack(anchor="w", pady=(10, 8))
    tk.Label(
        page,
        text=description,
        bg=BG,
        fg=MUTED,
        font=("Segoe UI", 10)
    ).pack(anchor="w")

    if name == "Live Monitoring":

      #MAIN MONITORING PANEL
      live_panel = tk.Frame(
          page,
          bg=PANEL,
          highlightbackground=BORDER,
          highlightthickness=1
      )
      live_panel.pack(
        fill="both",
        expand=True,
        pady=(25, 10)  
      )

      #panel heading
      panel_header = tk.Frame(live_panel, bg=PANEL)
      panel_header.pack(fill="x", padx=22, pady=20)

      heading_left = tk.Frame(panel_header, bg=PANEL)
      heading_left.pack(side="left")

      tk.Label(
          heading_left,
          text="SECURITY EVENT STREAM",
          bg=PANEL,
          fg=WHITE,
          font=("Segoe UI", 13, "bold")
      ).pack(anchor="w")
      tk.Label(
          heading_left,
          text="Incoming authentication and Network events",
          bg=PANEL,
          fg=MUTED,
          font=("Segoe UI", 9)
      ).pack(anchor="w", pady=(4, 0))

      #live status indicator
      tk.Label(
          panel_header,
          text="⨀ LIVE | AUTO REFRESH",
          bg="#153326",
          fg=GREEN,
          font=("Segoe UI", 9, "bold"),
          padx=12,
          pady=8
      ).pack(side="right")

      #Divider
      tk.Frame(
          live_panel,
          bg=BORDER,
          height=1
      ).pack(fill="x", padx=20)

      #Table headings
      table_header = tk.Frame(
          live_panel,
          bg="#111915"
      )
      table_header.pack(fill="x", padx=15, pady=(15, 5))

      table_header.grid_columnconfigure(0, weight=2)
      table_header.grid_columnconfigure(1, weight=1)
      table_header.grid_columnconfigure(2, weight=1)

      for column, heading in enumerate(
          ["TIMESTAMP", "SOURCE IP ADDRESS", "EVENT TYPE"]
      ):
          tk.Label(
              table_header,
              text=heading,
              bg="#111915",
              fg=MUTED,
              font=("Segoe UI", 8, "bold"),
              anchor="w",
              padx=10,
              pady=12
          ).grid(
              row=0,
              column=column,
              sticky="ew"
          )
      live_events = tk.Frame(
          live_panel,
          bg=PANEL
      )
      live_events.pack(
          fill="both",
          expand=True,
          padx=15,
          pady=10
      )
 # threat detection
    elif name == "Threat Detection":

        threat_frame = tk.Frame(
            page,
            bg=PANEL,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        threat_frame.pack(
            fill="both",
            expand=True,
            pady=25
        )

        tk.Label(
            threat_frame,
            text="DETECTED SECURITY THREATS",
            bg=PANEL,
            fg=RED,
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=20, pady=20)

        #threat summary card
        summary_frame = tk.Frame(
            threat_frame,
            bg=PANEL
        )
        summary_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )
        #retrieve threat statistics
        try:
            connection = sqlite3.connect("ids_database.db")
            cursor = connection.cursor()
            cursor.execute("""
                SELECT
                    COUNT(*),
                    COALESCE(SUM(
                        CASE
                            WHEN threat_level = 'HIGH'
                            THEN 1 ELSE 0
                        END
                    ), 0),
                    COUNT(DISTINCT ip_address)
                FROM incidents
            """)
            threat_stats = cursor.fetchone()
            connection.close()

        except sqlite3.Error as error:
            print("Threat summary error:", error)
            threat_stats = (0, 0, 0)

        summary_cards = [
            ("TOTAL INCIDENT", threat_stats[0], GREEN),
            ("HIGH-RISK THREATS", threat_stats[1], RED),
            ("SUSPICIOUS IPs", threat_stats[2], WHITE)
        ]
        for title, value, color in summary_cards:
            card = tk.Frame(
                summary_frame,
                bg=SIDEBAR,
                highlightbackground=BORDER,
                highlightthickness=1
            )
            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=5,
                pady=5
            )
            tk.Label(
                card,
                text=title,
                bg=SIDEBAR,
                fg=MUTED,
                font=("Segoe UI", 9, "bold")
            ).pack(
                anchor="w",
                padx=15,
                pady=(12, 5)
            )
            tk.Label(
                card,
                text=str(value),
                bg=SIDEBAR,
                fg=color,
                font=("Segoe UI", 22, "bold")
            ).pack(
                anchor="w",
                padx=15,
                pady=(0, 12)
            )

        columns = (
            "ip_address",
            "failed_attempts",
            "threat_level",
            "detection_time"
        )

        # Table styling
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Nightwatch.Treeview",
            background=PANEL,
            foreground=WHITE,
            fieldbackground=PANEL,
            rowheight=38,
            borderwidth=0,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Nightwatch.Treeview.Heading",
            background=SIDEBAR,
            foreground=GREEN,
            font=("Segoe UI", 9, "bold"),
            relief="flat"
        )

        style.map(
            "Nightwatch.Treeview",
            background=[("selected", "#263D32")],
            foreground=[("selected", WHITE)]
        )

        # Create table
        threat_table = ttk.Treeview(
            threat_frame,
            columns=columns,
            show="headings",
            style="Nightwatch.Treeview",
            height=12
        )

        # Table headings
        threat_table.heading(
            "ip_address",
            text="SOURCE IP ADDRESS"
        )

        threat_table.heading(
            "failed_attempts",
            text="FAILED ATTEMPTS"
        )

        threat_table.heading(
            "threat_level",
            text="THREAT LEVEL"
        )

        threat_table.heading(
            "detection_time",
            text="DETECTION TIME"
        )

        # Column widths
        threat_table.column("ip_address", width=180)
        threat_table.column("failed_attempts", width=150)
        threat_table.column("threat_level", width=130)
        threat_table.column("detection_time", width=200)

        threat_table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        # Retrieve high-risk incidents
        try:

            connection = sqlite3.connect("ids_database.db")
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    ip_address,
                    failed_attempts,
                    threat_level,
                    detection_time
                FROM incidents
                WHERE threat_level = 'HIGH'
                ORDER BY id DESC
            """)

            records = cursor.fetchall()
            connection.close()

            if records:

                for record in records:

                    threat_table.insert(
                        "",
                        "end",
                        values=record
                    )

            else:

                tk.Label(
                    threat_frame,
                    text="NO HIGH-RISK THREATS DETECTED YET.",
                    bg=PANEL,
                    fg=MUTED,
                    font=("Segoe UI", 10)
                ).pack(pady=10)

        except sqlite3.Error as error:

            print("Threat detection database error:", error)


    elif name == "Incident History":
        history_frame = tk.Frame(
            page,
            bg=PANEL,
            highlightbackground=BORDER,
            highlightthickness=1
        ) 
        history_frame.pack(
            fill="both",
            expand=True,
            pady=25
        ) 
        tk.Label(
            history_frame,
            text="ALL RECORDED INCIDENTS",
            bg=PANEL,
            fg=GREEN,
            font=("Segoe UI", 13, "bold")
        ) .pack(anchor="w", padx=20, pady=20)  

        columns = (
            "event_id",
            "timestamp",
            "ip_address",
            "event_type",
            "status",
        )  

        history_table = ttk.Treeview(
            history_frame,
            columns=columns,
            show="headings",
            style="Nightwatch.Treeview",
            height=12
        )
        #column headings
        history_table.heading(
            "event_id",
            text="EVENT ID"
        )

        history_table.heading(
            "timestamp",
            text="TIMESTAMP"
        )
        history_table.heading(
            "ip_address",
            text="SOURCE IP ADDRESS"
        )
        history_table.heading(
            "event_type",
            text="EVENT TYPE"
        )
        history_table.heading(
            "status",
            text="STATUS"
        )
        #COLUNMS WIDTHS
        history_table.column("event_id", width=700, anchor="center")
        history_table.column("timestamp", width=180)
        history_table.column("ip_address", width=160)
        history_table.column("event_type", width=180)
        history_table.column("status", width=110, anchor="center")

        #row colors
        history_table.tag_configure(
            "successful",
            foreground=GREEN
        )
        history_table.tag_configure(
            "failed",
            foreground=RED
        )
        history_table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )
        #RETRIEVE ALL RECORDED SECURITY EVENTS
        try:
            connection = sqlite3.connect("ids_database.db")
            cursor = connection.cursor()

            cursor.execute("""
                SELECT id, event_time, ip_address, event_type
                FROM security_events
                ORDER BY id DESC
            """)

            records = cursor.fetchall()
            connection.close()

            for record in records:
                event_id, event_time, ip_address, event_type=record

                if event_type in (
                    "SUCCESSFUL_LOGIN",
                    "SUCCESFUL_LOGIN"
                ):
                    status = "SUCCESSFUL"
                    tag = "successful"
                    display_event = "SUCCESSFUL LOGIN"

                elif event_type == "FAILED_LOGIN":
                    status = "FAILED"
                    tag = "failed"
                    display_event = "FAILED_LOGIN"

                else:
                    status = "OTHER"
                    tag = ""
                    display_event = event_type

                history_table.insert(
                    "",
                    "end",
                    values=(
                        event_id,
                        event_time,
                        ip_address,
                        display_event,
                        status
                    ),
                    tags=(tag,)
                )
            if not records:
                tk.Label(
                    history_frame,
                    text="No security events recorded yet.",
                    bg=PANEL,
                    fg=MUTED,
                    font=("Segoe UI", 10)
                ).pack(pady=10)
        except sqlite3.Error as error:
            print("Incident History database error:", error)

    elif name == "Analytics":
        analytics_frame = tk.Frame(
            page,
            bg=BG
        )
        analytics_frame.pack(
            fill="both",
            expand=True,
            pady=15
        )
        #page introduction
        tk.Label(
            analytics_frame,
            text="SECURITY ANALYTICS",
            bg=BG,
            fg=GREEN,
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            analytics_frame,
            text="Visual analysis of recorded security incidents.",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(0, 15))

        #Retrieve actual database information
        
        try:
            connection = sqlite3.connect("ids_database.db")
            cursor = connection.cursor()

            # Incidents grouped by threat level
            cursor.execute("""
                SELECT threat_level, COUNT(*)
                FROM incidents
                GROUP BY threat_level
            """)
            threat_data = cursor.fetchall()

           # Incidents grouped by detection date
            cursor.execute("""
                SELECT DATE(detection_time), COUNT(*)
                FROM incidents
                WHERE detection_time IS NOT NULL
                GROUP BY DATE(detection_time)
                ORDER BY DATE(detection_time)
            """)
            daily_data = cursor.fetchall()

            # Close only after retrieving both datasets
            connection.close()

        except sqlite3.Error as error:
            print("Analytics database error:", error)

            threat_data = []
            daily_data = []
        #create matplotlib figure
        figure = Figure(
            figsize=(11, 7),
            dpi=100,
            facecolor=BG
        )
        grid = figure.add_gridspec(
            2, 2,
            hspace=0.45,
            wspace=0.3
        )
        bar_ax = figure.add_subplot(grid[0, 0])
        pie_ax = figure.add_subplot(grid[0, 1])
        line_ax = figure.add_subplot(grid[1, 1])

        #dark chart backgrounds
        for ax in [bar_ax, pie_ax, line_ax]:
            ax.set_facecolor(PANEL)
            ax.tick_params(colors=WHITE)

            for spine in ax.spines.values():
                spine.set_color(BORDER)

        #1. BAR GRAPH
        bar_ax.set_title(
            "INCIDENTS BY THREAT LEVEL",
            color=WHITE,
            fontsize=10,
            fontweight="bold",
            pad=12
        )
        if threat_data:
            levels = [row[0] for row in threat_data]
            counts = [row[1] for row in threat_data]

            level_colors = {
                "LOW": GREEN,
                "MEDIUM": "#F5C542",
                "HIGH": RED
            }
            colors = [
                level_colors.get(level, "#6C8EBF")
                for level in levels
            ]
            bars = bar_ax.bar(
                levels,
                counts,
                color=colors,
                width=0.55
            )
            bar_ax.set_ylabel(
                "Number of incidents",
                color=MUTED
            )
            for bar in bars:
                bar_ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_height(),
                    str(int(bar.get_height())),
                    ha="center",
                    va="bottom",
                    color=WHITE,
                    fontsize=9
                )
            bar_ax.grid(
                axis="y",
                alpha=0.15
            )
        else:
            bar_ax.text(
                0.5, 0.5,
                "No incident data available",
                ha="center",
                va="center",
                color=MUTED,
                transform=bar_ax.transAxes
            )

            #2. pie chart
        pie_ax.set_title(
            "THREAT DISTRIBUTION",
            color=WHITE,
            fontsize=10,
            fontweight="bold",
            pad=12
        )

        if threat_data:
            levels = [row[0] for row in threat_data]
            counts = [row[1] for row in threat_data]

            pie_colors = {
                "LOW": GREEN,
                "MEDIUM": "#F5C542",
                "HIGH": RED
            }

            colors = [
                pie_colors.get(level, "#6C8EBF")
                for level in levels
            ]
            pie_ax.pie(
                counts,
                labels=levels,
                colors=colors,
                autopct="%1.1f%%",
                startangle=90,
                textprops={"color": WHITE, "fontsize": 9},
                wedgeprops={"edgecolor": BG, "linewidth": 2}
            )
        else:
            pie_ax.text(
                0.5, 0.5,
                "No incident data available",
                ha="center",
                va="center",
                color=MUTED,
                transform=pie_ax.transAxes
            )
        #line graph
        line_ax.set_title(
            "SECURITY INCIDENTS OVER TIME",
            color=WHITE,
            fontsize=10,
            fontweight="bold",
            pad=12
        )
        if daily_data:
            dates=[row[0] for row in daily_data]
            daily_counts=[row[1] for row in daily_data]

            line_ax.plot(
                dates,
                daily_counts,
                color=GREEN,
                marker="o",
                markersize=6,
                linewidth=2
            )
            line_ax.set_xlabel(
                "Detection date",
                color=MUTED
            )
            line_ax.set_ylabel(
                "Number of incidents",
                color=MUTED
            )
            line_ax.tick_params(
                axis="x",
                rotation=25
            )
            line_ax.grid(
                alpha=0.15
            )
        else:
            line_ax.text(
                0.5, 0.5,
                "No incident history available",
                ha="center",
                va="center",
                color=MUTED,
                transform=line_ax.transAxes
            )
            #display the three graphs
        figure.tight_layout(pad=2)
        chart_canvas = FigureCanvasTkAgg(
            figure,
            master=analytics_frame
            )
        chart_canvas.draw()
        chart_canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )
    elif name == "Settings":
        settings_frame = tk.Frame(
            page,
            bg=BG
        )
        settings_frame.pack(
            fill="both",
            expand=True,
            pady=15
        )

        #page introduction
        tk.Label(
            settings_frame,
            text="SYSTEM SETTINGS",
            bg=BG,
            fg=GREEN,
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
        settings_frame,
        text="Configure and manage NIGHTWATCH security operations.",
        bg=BG,
        fg=MUTED,
        font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(0, 20))

        #settings container
        settings_content = tk.Frame(
            settings_frame,
            bg=BG
        )
        settings_content.pack(
            fill="both",
            expand=True
        )
        #general settings
        general_card= tk.Frame(
            settings_content,
            bg=PANEL,
            padx=20,
            pady=18
        )
        general_card.pack(
            fill="both",
            pady=(0, 15)
        )
        tk.Label(
            general_card,
            text="GENERAL CONFIGURATION",
            bg=PANEL,
            fg=GREEN,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", pady=(0, 12))
        tk.Label(
            general_card,
            text="System Name",
            bg=BG,
            fg=WHITE,
            font=("Segoe UI", 9)
        ).pack(anchor="w")

        system_name = tk.Entry(
            general_card,
            bg=BG,
            fg=WHITE,
            font=("Segoe UI", 10)
        )
        system_name.insert(0, "NIGHTWATCH")
        system_name.pack(fill="x", pady=(5, 12), ipady=7)

        tk.Label(
            general_card,
            text="Dashbord Refresh Interval(seconds)",
            bg=PANEL,
            fg=WHITE,
            font=("Segoe UI", 9)
        ).pack(anchor="w")

        dashboard_interval = tk.Entry(
            general_card,
            bg=BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            font=("Segoe UI", 10)
        )
        dashboard_interval.insert(0, "5")
        dashboard_interval.pack(fill="x", pady=(5, 5),)

        #security settings
        security_card = tk.Frame(
            settings_content,
            bg=PANEL,
            padx=20,
            pady=18
        )
        security_card.pack(
            fill="x",
            pady=(0, 15)
        )
        tk.Label(
            security_card,
            text="SECURITY CONFIGURATION",
            bg=PANEL,
            fg=GREEN,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", pady=(0, 12))

        tk.Label(
            security_card,
            text="Failed Login Threshold",
            bg=BG,
            fg=WHITE,
            font=("Segoe UI", 9)
        ).pack(anchor="w")

        login_threshold = tk.Entry(
            security_card,
            bg=BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            font=("Segoe UI", 10)
        )
        login_threshold.insert(0, "5")
        login_threshold.pack(fill="x", pady=(5, 12), ipady=7)

        tk.Label(
            security_card,
            text="Detection Time Window (seconds)",
            bg=PANEL,
            fg=WHITE,
            font=("Segoe UI", 9)
        ).pack(anchor="w")

        detection_window = tk.Entry(
            security_card,
            bg=BG,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            font=("Segoe UI", 10)
        )
        detection_window.insert(0, "60")
        detection_window.pack(fill="x", pady=(5, 5), ipady=7)

        #save settings
        save_status = tk.Label(
            settings_content,
            text="",
            bg=BG,
            fg=GREEN,
            font=("Segoe UI", 9)
        )
        save_status.pack(anchor="w", pady=8)

        def save_settings():
            try:
                name_value = system_name.get().strip()
                refresh_value = int(dashboard_interval.get())
                threshold_value = int(login_threshold.get())
                window_value = int(detection_window.get())

                if not name_value:
                    raise ValueError
                if min(
                    refresh_value,
                    threshold_value,
                    window_value
                ) <= 0:
                    raise ValueError

                save_status.config(
                    text="Settings validated succesfully.",
                    fg=GREEN
                )
            except ValueError:
                save_status.config(
                    text="Please enter valid positive numbers and a system name.",
                    fg=RED
                )
                save_button = tk.Button(
                    settings_content,
                    text="SAVE SETTINGS",
                    command=save_settings,
                    bg=GREEN,
                    fg=BG,
                    activebackground="#00C853",
                    activeforeground=BG,
                    relief="flat",
                    font=("Segoe UI", 9, "bold"),
                    cursor="hand2",
                    padx=20,
                    pady=10
                )
                save_button.pack(anchor="e", pady=10)


    pages[name] = page


# ==============================
# FOOTER
# ==============================

footer = tk.Frame(content, bg=BG)
footer.pack(fill="x", padx=30, pady=(0, 15))

tk.Label(
    footer,
    text="NIGHTWATCH  |  INTRUSION DETECTION SYSTEM",
    bg=BG,
    fg=MUTED,
    font=("Segoe UI", 8)
).pack(side="left")

tk.Label(
    footer,
    text="PROTECTED BY NIGHTWATCH",
    bg=BG,
    fg=GREEN,
    font=("Segoe UI", 8, "bold")
).pack(side="right")

def refresh_live_monitoring():
    for widget in live_events.winfo_children():
        widget.destroy()

    try:
        with open("security.log", "r") as file:
            lines = file.readlines()

    except FileNotFoundError:
        lines = []
        print("security.log was not found.")
    except OSError as error:
        lines = []
        print("Log reading error:", error)

    latest_events = lines[-20:]
    if not latest_events:
        tk.Label(
            live_events,
            text="Waiting for security events....",
            bg=PANEL,
            fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(pady=30)
    else:
        for index, line in enumerate(reversed(latest_events)):
            parts = [item.strip() for item in line.split(",")]
            if len(parts) !=3:
                continue
            timestamp, ip_address, event = parts
            is_failed = event == "FAILED_LOGIN"

            event_color = RED if is_failed else GREEN
            event_bg = ("#35191D" if is_failed else "#153326")
            row_bg = ("#18221E" if index % 2 == 0 else PANEL)
            event_row = tk.Frame(
                live_events,
                bg=row_bg
            )
            event_row.pack(
                fill="x",
                pady=3
            )
            event_row.grid_columnconfigure(0,  weight=2)
            event_row.grid_columnconfigure(1, weight=1)
            event_row.grid_columnconfigure(2, weight=1)

            tk.Label(
                event_row,
                text=timestamp,
                bg=row_bg,
                fg=MUTED,
                font=("Segoe UI", 9),
                anchor="w",
                padx=10,
                pady=12
            ).grid(
                row=0,
                column=0,
                sticky="ew"
            )
            tk.Label(
                event_row,
                text=ip_address,
                bg=row_bg,
                fg=WHITE,
                font=("Segoe UI", 9, "bold"),
                anchor="w",
                padx=10
            ).grid(
                row=0,
                column=1,
                sticky="ew"
            )
            tk.Label(
                event_row,
                text=event,
                bg=event_bg,
                fg=event_color,
                font=("Segoe UI", 8, "bold"),
                padx=10,
                pady=5
            ).grid(
                row=0,
                column=2,
                sticky="w",
                padx=10,
                pady=5
            )

    root.after(3000, refresh_live_monitoring)


# ==============================
# START APPLICATION
# ==============================
refresh_dashboard()
refresh_live_monitoring()
refresh_threat_monitoring()

root.mainloop()