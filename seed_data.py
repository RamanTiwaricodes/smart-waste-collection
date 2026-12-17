"""
Optional Sample Seed Data Setup Script (BCA Minor Project Demo Helper).

Run this script manually ONLY if you want to populate smart_waste_db with
sample admin, worker, and citizen accounts plus initial complaints for testing.

Usage:
    python seed_data.py
"""

import os
import sys
from werkzeug.security import generate_password_hash
from app import create_app
from db.connection import execute_transaction, query_one


def seed_database():
    """Insert sample accounts, worker profiles, complaints, assignments, and history."""
    app = create_app()
    with app.app_context():
        existing_admin = query_one("SELECT id FROM users WHERE email = %s", ("admin@smartwaste.local",))
        if existing_admin:
            print("Seed data already exists (admin@smartwaste.local found). Skipping.")
            return

        def _insert_seed(conn, cursor):
            # 1. Admin Account
            cursor.execute(
                """
                INSERT INTO users (full_name, email, phone, address, area, password_hash, role, is_active)
                VALUES (%s, %s, %s, %s, %s, %s, 'admin', 1)
                """,
                (
                    "Municipal Admin",
                    "admin@smartwaste.local",
                    "9800000001",
                    "Municipal Sanitation HQ, Civic Center",
                    "Central Zone",
                    generate_password_hash("Admin@123"),
                ),
            )
            admin_id = cursor.lastrowid

            # 2. Sample Workers + Worker Profiles
            workers_data = [
                ("Ramesh Kumar", "ramesh.worker@smartwaste.local", "9811111001", "Sector 4", "WRK-101", "DL-01-SW-1021", "Available"),
                ("Suresh Verma", "suresh.worker@smartwaste.local", "9811111002", "Green Park", "WRK-102", "DL-01-SW-2045", "Available"),
                ("Anita Devi", "anita.worker@smartwaste.local", "9811111003", "Model Town", "WRK-103", "DL-01-SW-3088", "Busy"),
            ]
            worker_ids = []
            for name, email, phone, area, code, vehicle, avail in workers_data:
                cursor.execute(
                    """
                    INSERT INTO users (full_name, email, phone, address, area, password_hash, role, is_active)
                    VALUES (%s, %s, %s, %s, %s, %s, 'worker', 1)
                    """,
                    (name, email, phone, f"Sanitation Depot, {area}", area, generate_password_hash("Worker@123")),
                )
                w_id = cursor.lastrowid
                worker_ids.append(w_id)
                cursor.execute(
                    """
                    INSERT INTO worker_profiles (user_id, worker_code, assigned_area, vehicle_number, availability_status)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (w_id, code, area, vehicle, avail),
                )

            # 3. Sample Citizens
            citizens_data = [
                ("Aarav Sharma", "aarav@example.com", "9822222001", "House 42, Street 3", "Sector 4"),
                ("Priya Nair", "priya@example.com", "9822222002", "B-19, Rose Avenue", "Green Park"),
                ("Rohan Mehta", "rohan@example.com", "9822222003", "Plot 11, Phase 2", "Model Town"),
            ]
            citizen_ids = []
            for name, email, phone, addr, area in citizens_data:
                cursor.execute(
                    """
                    INSERT INTO users (full_name, email, phone, address, area, password_hash, role, is_active)
                    VALUES (%s, %s, %s, %s, %s, %s, 'citizen', 1)
                    """,
                    (name, email, phone, addr, area, generate_password_hash("Citizen@123")),
                )
                citizen_ids.append(cursor.lastrowid)

            # 4. Sample Complaints across statuses & waste types
            complaints_data = [
                ("SWC-20261210-A1B2C3", citizen_ids[0], "Wet", "Overflowing organic waste bin near market entrance.", "House 42, Street 3", "Sector 4", "Resolved", "Cleared and sanitized bin area.", worker_ids[0]),
                ("SWC-20261212-D4E5F6", citizen_ids[1], "Plastic", "Accumulated plastic bottles and packaging near park gate.", "B-19, Rose Avenue", "Green Park", "In Progress", "Pickup vehicle dispatched to site.", worker_ids[1]),
                ("SWC-20261214-G7H8J9", citizen_ids[2], "E-waste", "Old UPS batteries and broken monitors left by roadside.", "Plot 11, Phase 2", "Model Town", "Assigned", None, worker_ids[2]),
                ("SWC-20261216-K2L3M4", citizen_ids[0], "Dry", "Large stack of wet cardboard cartons blocking lane.", "House 42, Street 3", "Sector 4", "Pending", None, None),
                ("SWC-20261217-N5P6Q7", citizen_ids[1], "Other", "Mixed street debris after storm cleanup.", "B-19, Rose Avenue", "Green Park", "Pending", None, None),
            ]

            for tid, cid, wtype, desc, addr, area, status, res_note, wid in complaints_data:
                cursor.execute(
                    """
                    INSERT INTO complaints (tracking_id, citizen_id, waste_type, description, address, area, status, resolution_remarks)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (tid, cid, wtype, desc, addr, area, status, res_note),
                )
                comp_id = cursor.lastrowid

                # Initial submission history
                cursor.execute(
                    """
                    INSERT INTO complaint_status_history (complaint_id, status, remarks, changed_by)
                    VALUES (%s, 'Pending', 'Waste collection complaint submitted by citizen.', %s)
                    """,
                    (comp_id, cid),
                )

                if wid is not None:
                    cursor.execute(
                        """
                        INSERT INTO assignments (complaint_id, worker_id, assigned_by, worker_remarks)
                        VALUES (%s, %s, %s, %s)
                        """,
                        (comp_id, wid, admin_id, res_note),
                    )
                    cursor.execute(
                        """
                        INSERT INTO complaint_status_history (complaint_id, status, remarks, changed_by)
                        VALUES (%s, 'Assigned', 'Assigned to area field worker.', %s)
                        """,
                        (comp_id, admin_id),
                    )

                if status == "In Progress":
                    cursor.execute(
                        """
                        INSERT INTO complaint_status_history (complaint_id, status, remarks, changed_by)
                        VALUES (%s, 'In Progress', 'Worker reached location and started waste collection.', %s)
                        """,
                        (comp_id, wid),
                    )
                elif status == "Resolved":
                    cursor.execute(
                        """
                        INSERT INTO complaint_status_history (complaint_id, status, remarks, changed_by)
                        VALUES (%s, 'Resolved', %s, %s)
                        """,
                        (comp_id, res_note or "Waste collected and area cleaned.", wid),
                    )

        execute_transaction(_insert_seed)
        print("Sample data inserted into smart_waste_db successfully!")
        print("\nDemo Login Credentials:")
        print("  Admin  : admin@smartwaste.local  / Admin@123")
        print("  Worker : ramesh.worker@smartwaste.local / Worker@123")
        print("  Citizen: aarav@example.com       / Citizen@123")


if __name__ == "__main__":
    try:
        seed_database()
    except Exception as exc:
        print(f"Error seeding database: {exc}", file=sys.stderr)
        sys.exit(1)
