# File: db_setup.py
# Purpose: Create the database file and define the table schema.

import sqlite3

DATABASE_NAME = "intelligence_platform.db"

def create_connection():
    """Create a database connection to the SQLite database."""
    conn = None
    try:
        # Use check_same_thread=False for Streamlit compatibility
        conn = sqlite3.connect(DATABASE_NAME, check_same_thread=False)
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None

def create_tables(conn):
    """Create the necessary tables (users and incidents)."""
    
    # Table for secure user authentication
    sql_create_users_table = """ CREATE TABLE IF NOT EXISTS users (
                                    id integer PRIMARY KEY,
                                    username text NOT NULL UNIQUE,
                                    password_hash text NOT NULL,
                                    role text NOT NULL DEFAULT 'user'
                                ); """

    # Table for the first domain data (Cybersecurity Incidents)
    sql_create_incidents_table = """ CREATE TABLE IF NOT EXISTS cyber_incidents (
                                        incident_id text PRIMARY KEY,
                                        date_reported text NOT NULL,
                                        incident_type text,
                                        severity text NOT NULL,
                                        status text NOT NULL,
                                        description text
                                    ); """

    try:
        cursor = conn.cursor()
        cursor.execute(sql_create_users_table)
        cursor.execute(sql_create_incidents_table)
        conn.commit()
        print("Database tables created successfully.")
    except sqlite3.Error as e:
        print(f"Error creating tables: {e}")

if __name__ == '__main__':
    conn = create_connection()
    if conn:
        create_tables(conn)
        conn.close()