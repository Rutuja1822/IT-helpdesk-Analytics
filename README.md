# 📊 IT Helpdesk Analytics & Automated Reporting Pipeline

![Python](https://img.shields.io/badge/Python-3.11-blue.svg)
![SQLite](https://img.shields.io/badge/SQLite-3.45-blue.svg)
![HTML](https://img.shields.io/badge/HTML-5-orange.svg)
![CSS](https://img.shields.io/badge/CSS-3-blue.svg)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6-yellow.svg)

---

## 📌 Project Overview

This project is a **complete ETL (Extract, Transform, Load) pipeline** designed for IT helpdesk analytics. It automates the entire data lifecycle – from generating mock support tickets, cleaning the data, storing it in a relational database, running analytical SQL queries, and finally presenting the insights through an interactive HTML dashboard.

The dashboard features **real-time priority filtering** using JavaScript, allowing managers to instantly view High, Medium, or Low priority tickets.

---

## 🎯 Objective

To provide IT managers with **instant, actionable insights** without any manual data manipulation. Key metrics include:
- Total tickets logged
- Top-performing support agents
- Ticket distribution by priority (High/Medium/Low)
- Status breakdown (Resolved/Pending/Closed)
- **Interactive filter** to view specific priority levels

---

## 🛠️ Technologies Used

| Technology | Purpose |
| :--- | :--- |
| **Python** | Data generation, data cleaning, ETL logic, and SQL integration |
| **SQLite** | Lightweight relational database for storing structured ticket data |
| **SQL** | Analytical queries using `GROUP BY`, `COUNT`, `ORDER BY`, and aggregations |
| **HTML** | Structure of the dashboard |
| **CSS** | Professional styling, color-coded priorities (Red/Orange/Green), responsive design |
| **JavaScript** | Interactive priority filter (dropdown) for real-time table filtering |

---

## 📁 Project Structure

```
IT-helpdesk-Analytics/
│
├── pipeline.py          # Main Python script (Generate → Clean → Load → Analyze → Report)
├── README.md            # Project documentation (this file)
├── .gitignore           # Files excluded from version control
│
├── Generated Files (after running pipeline.py):
│   ├── tickets.csv      # Raw mock ticket data (500 records)
│   ├── helpdesk.db      # SQLite database
│   └── dashboard.html   # Interactive HTML dashboard
```

---

## 🚀 How to Run the Project

### Prerequisites
- **Python 3.x** installed on your system.

### Step 1: Clone the Repository
```bash
git clone https://github.com/Rutuja1822/IT-helpdesk-Analytics.git
cd IT-helpdesk-Analytics
```

### Step 2: Run the Pipeline
```bash
python pipeline.py
```

### Step 3: View the Dashboard
After the script completes, open the generated file in your browser:
```bash
# Windows
start dashboard.html

# macOS
open dashboard.html

# Linux
xdg-open dashboard.html
```

---

## 📊 Dashboard Features

### 1. KPI Summary Cards
- **Total Tickets** – Overall ticket count.
- **Top Agent** – The agent who resolved the most tickets.
- **Pending / Open** – Tickets that are not yet closed.

### 2. Agent Performance Table
A ranked list of IT agents based on the number of tickets they resolved.

### 3. Priority Distribution Table
A color-coded breakdown of tickets by priority:
- **High (Red)** – Critical issues
- **Medium (Orange)** – Standard issues
- **Low (Green)** – Minor issues

### 4. Interactive Filter (JavaScript)
A dropdown filter allows users to show All, High, Medium, or Low priority tickets instantly.

### 5. Auto-Generated Timestamp
The footer displays the exact date and time when the report was generated.

---

## 📈 Sample SQL Queries Used

```sql
-- Top performing agents
SELECT agent, COUNT(*) as total 
FROM tickets 
GROUP BY agent 
ORDER BY total DESC;

-- Priority distribution
SELECT priority, COUNT(*) as total 
FROM tickets 
GROUP BY priority;

-- Ticket status breakdown
SELECT status, COUNT(*) as total 
FROM tickets 
GROUP BY status;
```

---

## 💡 Future Enhancements

- Add bar charts for visual representation of agent performance.
- Integrate Month-over-Month trend analysis using SQL Window Functions.
- Deploy as a live web application using Flask.
- Add email alerts for High priority ticket surges.

---

## 👤 Author

**Rutuja Yogesh Pandure**  
[![GitHub](https://img.shields.io/badge/GitHub-Rutuja1822-black?style=flat&logo=github)](https://github.com/Rutuja1822)

---

## 📝 License

This project is open-source and available under the **MIT License**.

---

## ⭐ Show Your Support

If you found this project helpful, please give it a ⭐ on GitHub!
