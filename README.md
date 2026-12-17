# Smart Waste Collection & Management Portal

A full-stack, responsive web application built for a **BCA Minor Project** using **Python (Flask)**, **MySQL**, **Jinja2**, **HTML5**, **CSS3**, **Bootstrap 5**, **JavaScript**, and **Chart.js**.

---

## Key Features

### 1. Citizen Module
- Register, Sign In, and Sign Out securely.
- Citizen Dashboard showing Total Complaints, Pending Requests, In-Progress Requests, and Resolved Requests.
- Submit Waste Collection Complaints with category (`Wet`, `Dry`, `Plastic`, `E-waste`, `Other`), description, area, address, and optional photo upload.
- Automatic unique Tracking ID generation (`SWC-YYYYMMDD-XXXXXX`).
- Live Complaint Tracking (`/track`) and detailed Status History timeline.
- Search, filter, and paginate personal complaint history.
- Edit personal profile and change password.

### 2. Admin Module
- Role-protected Admin Dashboard with live KPIs, **Chart.js** category/area analytics, and Recent Activity feed.
- Search, filter, and paginate all complaints across areas and waste categories.
- Assign or reassign complaints to active field workers.
- Update complaint statuses (`Pending`, `Assigned`, `In Progress`, `Resolved`, `Rejected`) with remarks.
- Manage Citizens and Field Workers (create new worker accounts, update zone/vehicle/availability, activate/deactivate accounts).
- View Area-Wise and Waste-Category Reports + export CSV reports.

### 3. Worker Module
- Role-protected Worker Dashboard displaying assigned tasks, duty availability status (`Available`, `Busy`, `Offline`), and task counts.
- View citizen location details and uploaded waste photos.
- Update work status (`In Progress`, `Resolved`, `Rejected`) and record completion remarks.

### 4. UI / UX & Security
- **Light Mode (default)** and **Dark Mode** with a navbar toggle on every page, persisted in `localStorage`.
- Password hashing (`werkzeug.security`), Flask-WTF CSRF protection on all forms, parameterized SQL queries (`%s`), role-based access control decorators, and Pillow-verified image uploads.

---

## Project Structure

```text
Gcollector/
├── app.py                  # Flask application factory & entry point
├── config.py               # Environment-driven configuration (.env)
├── database.sql            # MySQL schema for smart_waste_db
├── seed_data.py            # Optional demo seed script
├── requirements.txt        # Python dependencies
├── .env.example            # Template for environment variables
├── db/
│   └── connection.py       # MySQL connection pool & query helpers
├── routes/
│   ├── main_routes.py      # Home, tracking, complaint detail, photo serving
│   ├── auth_routes.py      # Register, login, logout, profile
│   ├── citizen_routes.py   # Citizen dashboard, submit, history
│   ├── admin_routes.py     # Admin dashboard, complaints, users, reports
│   └── worker_routes.py    # Worker dashboard & status updates
├── utils/
│   ├── auth_helpers.py     # RBAC decorators & validation
│   ├── file_helpers.py     # Secure image validation & storage
│   └── tracking.py         # Unique tracking ID generator & constants
├── static/
│   ├── css/style.css       # Light & Dark mode CSS design system
│   ├── js/theme.js         # Theme toggle + Chart.js color sync
│   ├── js/main.js          # Image preview & validation helpers
│   └── uploads/            # Uploaded complaint photos
└── templates/              # Jinja2 HTML templates
```

---

## How to Run on Windows

### Step 1: Install Prerequisites
1. **Python 3.10+** (verified with Python 3.14)
2. **MySQL Server 8.0+** (or MySQL Community Server / XAMPP MySQL)

### Step 2: Create the MySQL Database (`smart_waste_db`)
Open **MySQL Command Line Client** (or MySQL Workbench) and run the schema file:

```sql
SOURCE C:/Users/ASUS-PC/OneDrive/Pictures/Documents/Desktop/Gcollector/database.sql;
```

Or from PowerShell (if `mysql` is in your `PATH`):

```powershell
mysql -u root -p < database.sql
```

### Step 3: Configure `.env`
Copy `.env.example` to `.env` and fill in your local MySQL password and a random `SECRET_KEY`:

```powershell
Copy-Item .env.example .env
```

Edit `.env`:
```ini
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-long-random-secret-key-here

DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password_here
DB_NAME=smart_waste_db
```

### Step 4: Set Up Python Virtual Environment & Install Packages
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Step 5 (Optional): Load Sample Demo Data
If you want sample Admin, Worker, and Citizen accounts plus initial complaints:
```powershell
python seed_data.py
```

### Step 6: Start the Flask Server
```powershell
python app.py
```
Open your browser and visit: **http://127.0.0.1:5000**
