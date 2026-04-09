import sqlite3
import pandas as pd

DB_NAME = "crm.db"


def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)


# -----------------------------
# Leads
# -----------------------------
def add_lead(name, email, phone, source, status, assigned_to, created_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO leads (name, email, phone, source, status, assigned_to, created_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, email, phone, source, status, assigned_to, created_date))
    conn.commit()
    conn.close()


def get_all_leads():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM leads ORDER BY lead_id DESC", conn)
    conn.close()
    return df


def delete_lead(lead_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM leads WHERE lead_id = ?", (lead_id,))
    conn.commit()
    conn.close()


# -----------------------------
# Customers
# -----------------------------
def add_customer(name, company, email, city, joined_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO customers (name, company, email, city, joined_date)
        VALUES (?, ?, ?, ?, ?)
    """, (name, company, email, city, joined_date))
    conn.commit()
    conn.close()


def get_all_customers():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM customers ORDER BY customer_id DESC", conn)
    conn.close()
    return df


def delete_customer(customer_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM customers WHERE customer_id = ?", (customer_id,))
    conn.commit()
    conn.close()


# -----------------------------
# Deals
# -----------------------------
def add_deal(customer_id, amount, stage, close_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO deals (customer_id, amount, stage, close_date)
        VALUES (?, ?, ?, ?)
    """, (customer_id, amount, stage, close_date))
    conn.commit()
    conn.close()


def get_all_deals():
    conn = get_connection()
    query = """
        SELECT
            d.deal_id,
            d.customer_id,
            c.name AS customer_name,
            d.amount,
            d.stage,
            d.close_date
        FROM deals d
        LEFT JOIN customers c ON d.customer_id = c.customer_id
        ORDER BY d.deal_id DESC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


def delete_deal(deal_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM deals WHERE deal_id = ?", (deal_id,))
    conn.commit()
    conn.close()