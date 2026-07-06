import sqlite3
import random
import csv
from datetime import datetime, timedelta

# =============================================
# PART 1: GENERATE MOCK DATA (Basic Python)
# =============================================
print("📝 Step 1: Generating 500 fake tickets...")

agents = ['Alice', 'Bob', 'Charlie', 'Diana']
issues = ['Server Down', 'VPN Issue', 'Password Reset', 'Email Failure', 'Printer Error']
priorities = ['High', 'Medium', 'Low']
statuses = ['Resolved', 'Pending', 'Closed']

# Create a CSV file with 500 random tickets
with open('tickets.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['ticket_id', 'agent', 'issue', 'priority', 'status', 'date'])
    for i in range(500):
        date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 180))
        writer.writerow([
            i + 1,
            random.choice(agents),
            random.choice(issues),
            random.choice(priorities),
            random.choice(statuses),
            date.strftime('%Y-%m-%d')
        ])

print("✅ tickets.csv created successfully!")

# =============================================
# PART 2: ETL - EXTRACT, TRANSFORM, LOAD (Basic SQL)
# =============================================
print("📝 Step 2: Cleaning data and loading into SQLite...")

conn = sqlite3.connect('helpdesk.db')
cursor = conn.cursor()

# Create the table
cursor.execute('''
CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER,
    agent TEXT,
    issue TEXT,
    priority TEXT,
    status TEXT,
    date TEXT
)
''')

# Read CSV, clean it, and insert into SQLite
with open('tickets.csv', 'r') as file:
    reader = csv.reader(file)
    next(reader)  # Skip the header row
    for row in reader:
        # Data Cleaning: If priority is empty, set to 'Low'
        if row[3] == '':
            row[3] = 'Low'
        # Insert into database
        cursor.execute("INSERT INTO tickets VALUES (?,?,?,?,?,?)", (row[0], row[1], row[2], row[3], row[4], row[5]))

conn.commit()
print("✅ Data loaded into helpdesk.db successfully!")

# =============================================
# PART 3: RUN ANALYTICAL SQL QUERIES
# =============================================
print("📝 Step 3: Running analytical SQL queries...")

# Query 1: Top performing agents
cursor.execute("SELECT agent, COUNT(*) as total FROM tickets GROUP BY agent ORDER BY total DESC")
top_agents = cursor.fetchall()

# Query 2: Tickets grouped by priority
cursor.execute("SELECT priority, COUNT(*) as total FROM tickets GROUP BY priority")
priority_counts = cursor.fetchall()

# Query 3: Tickets grouped by status
cursor.execute("SELECT status, COUNT(*) as total FROM tickets GROUP BY status")
status_counts = cursor.fetchall()

# Query 4: Total ticket count
cursor.execute("SELECT COUNT(*) FROM tickets")
total_tickets = cursor.fetchone()[0]

# Query 5: Pending + Open tickets (not closed)
cursor.execute("SELECT COUNT(*) FROM tickets WHERE status != 'Closed'")
pending_tickets = cursor.fetchone()[0]

# Query 6: Top agent name
top_agent_name = top_agents[0][0] if top_agents else 'N/A'

conn.close()
print("✅ SQL queries executed successfully!")

# =============================================
# PART 4: GENERATE DYNAMIC HTML REPORT (HTML + CSS + FIXED JS)
# =============================================
print("📝 Step 4: Generating dashboard.html with fixed filter...")

html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>IT Helpdesk Analytics</title>
    <style>
        body {{ 
            font-family: Arial, sans-serif; 
            background: #f4f4f9; 
            padding: 20px; 
        }}
        h1 {{ 
            color: #2c3e50; 
            text-align: center; 
        }}
        .container {{ 
            display: flex; 
            justify-content: space-around; 
            flex-wrap: wrap; 
        }}
        .card {{ 
            background: white; 
            padding: 20px; 
            border-radius: 10px; 
            box-shadow: 0 4px 8px rgba(0,0,0,0.1); 
            margin: 10px; 
            min-width: 150px; 
            text-align: center;
        }}
        .card h3 {{ 
            margin: 0; 
            color: #7f8c8d; 
            font-size: 14px; 
        }}
        .card p {{ 
            font-size: 32px; 
            font-weight: bold; 
            margin: 5px 0; 
            color: #2c3e50; 
        }}
        table {{ 
            width: 100%; 
            border-collapse: collapse; 
            margin-top: 20px; 
            background: white; 
            box-shadow: 0 4px 8px rgba(0,0,0,0.1); 
        }}
        th {{ 
            background: #3498db; 
            color: white; 
            padding: 12px; 
            text-align: left; 
        }}
        td {{ 
            padding: 10px; 
            border-bottom: 1px solid #ddd; 
        }}
        tr:hover {{ 
            background-color: #f5f5f5; 
        }}
        .high {{ 
            color: red; 
            font-weight: bold; 
        }}
        .medium {{ 
            color: orange; 
            font-weight: bold; 
        }}
        .low {{ 
            color: green; 
            font-weight: bold; 
        }}
        .footer {{
            text-align: center; 
            color: grey; 
            margin-top: 30px;
            font-size: 14px;
        }}
        .filter-box {{
            background: white; 
            padding: 15px; 
            border-radius: 8px; 
            margin: 20px 0; 
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        select {{
            padding: 8px 15px; 
            border-radius: 5px; 
            border: 1px solid #ccc; 
            font-size: 14px;
            cursor: pointer;
        }}
        select:hover {{
            border-color: #3498db;
        }}
    </style>

    <!-- FIXED JAVASCRIPT: Simpler and more reliable -->
    <script>
        function filterPriority() {{
            // 1. Get the value selected in the dropdown
            var selected = document.getElementById('priorityFilter').value;
            
            // 2. Get the table body where our rows live
            var tableBody = document.getElementById('priorityTableBody');
            
            // 3. Get all the rows inside the table body
            var rows = tableBody.getElementsByTagName('tr');
            
            // 4. Loop through each row
            for (var i = 0; i < rows.length; i++) {{
                var row = rows[i];
                var priorityCell = row.cells[0]; // First column (Priority)
                
                // 5. Show or hide based on selection
                if (selected === 'All' || priorityCell.innerText === selected) {{
                    row.style.display = ''; // Show
                }} else {{
                    row.style.display = 'none'; // Hide
                }}
            }}
        }}
    </script>
</head>
<body>
    <!-- HEADER -->
    <h1>📊 IT Helpdesk Dashboard</h1>
    
    <!-- TOP 3 SUMMARY CARDS -->
    <div class="container">
        <div class="card">
            <h3>Total Tickets</h3>
            <p>{total_tickets}</p>
        </div>
        <div class="card">
            <h3>Top Agent</h3>
            <p>{top_agent_name}</p>
        </div>
        <div class="card">
            <h3>Pending / Open</h3>
            <p>{pending_tickets}</p>
        </div>
    </div>

    <!-- TABLE 1: AGENT PERFORMANCE -->
    <h2>🏆 Agent Performance</h2>
    <table>
        <tr>
            <th>Agent</th>
            <th>Tickets Resolved</th>
        </tr>
        {''.join([f"<tr><td>{agent}</td><td>{count}</td></tr>" for agent, count in top_agents])}
    </table>

    <!-- FILTER DROPDOWN SECTION -->
    <div class="filter-box">
        <label for="priorityFilter" style="font-weight: bold; margin-right: 10px;">🔍 Filter by Priority:</label>
        <select id="priorityFilter" onchange="filterPriority()">
            <option value="All">All</option>
            <option value="High">High</option>
            <option value="Medium">Medium</option>
            <option value="Low">Low</option>
        </select>
    </div>

    <!-- TABLE 2: ISSUES BY PRIORITY (FIXED: Added specific ID for tbody) -->
    <h2>⚠️ Issues by Priority</h2>
    <table id="priorityTable">
        <thead>
            <tr><th>Priority</th><th>Count</th></tr>
        </thead>
        <tbody id="priorityTableBody">
            {''.join([f"<tr><td class='{priority.lower()}'>{priority}</td><td>{count}</td></tr>" for priority, count in priority_counts])}
        </tbody>
    </table>

    <!-- TABLE 3: TICKET STATUS -->
    <h2>📌 Ticket Status</h2>
    <table>
        <tr>
            <th>Status</th>
            <th>Count</th>
        </tr>
        {''.join([f"<tr><td>{status}</td><td>{count}</td></tr>" for status, count in status_counts])}
    </table>

    <!-- FOOTER -->
    <div class="footer">
        Report Auto-Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    </div>
</body>
</html>
"""

# Write the HTML file with UTF-8 encoding
with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ dashboard.html generated successfully!")
print("\n🎉 Pipeline completed! Open 'dashboard.html' in your browser to see the report.")
print("💡 Try the 'Filter by Priority' dropdown above the Priority table!")