import mysql.connector
from mysql.connector import Error

# Update these values to match your MySQL installation.
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",
}


def get_connection():
    return mysql.connector.connect(
        **DB_CONFIG,
        database="cyber_risk_management"
    )


def initialize_database():
    con = mysql.connector.connect(**DB_CONFIG)
    cur = con.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS cyber_risk_management")
    cur.execute("USE cyber_risk_management")

    cur.execute("""
        CREATE TABLE IF NOT EXISTS risks (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(150) NOT NULL,
            asset VARCHAR(150) NOT NULL,
            threat_type VARCHAR(80) NOT NULL,
            likelihood INT NOT NULL,
            impact INT NOT NULL,
            risk_score INT NOT NULL,
            risk_level VARCHAR(20) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS threats (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(150) NOT NULL,
            source VARCHAR(150),
            description TEXT,
            severity VARCHAR(20) NOT NULL,
            status VARCHAR(20) DEFAULT 'Open',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS training (
            id INT AUTO_INCREMENT PRIMARY KEY,
            employee VARCHAR(120) NOT NULL,
            topic VARCHAR(150) NOT NULL,
            status VARCHAR(30) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS compliance (
            id INT AUTO_INCREMENT PRIMARY KEY,
            control_name VARCHAR(150) NOT NULL,
            standard_name VARCHAR(100) NOT NULL,
            status VARCHAR(30) NOT NULL,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    con.commit()
    cur.close()
    con.close()


if __name__ == "__main__":
    initialize_database()
    print("Database and tables created successfully.")
