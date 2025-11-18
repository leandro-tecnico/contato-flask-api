import mysql.connector
from config import DB_CONFIG
from models.contact import Contact

class ContactDAO:
    def __init__(self):
        self.conn = mysql.connector.connect(**DB_CONFIG)
        self.cursor = self.conn.cursor(dictionary=True)

    def create(self, contact: Contact):
        sql = "INSERT INTO contacts (name, email, phone) VALUES (%s, %s, %s)"
        values = (contact.name, contact.email, contact.phone)
        self.cursor.execute(sql, values)
        self.conn.commit()
        return self.cursor.lastrowid

    def get_all(self):
        self.cursor.execute("SELECT * FROM contacts")
        return self.cursor.fetchall()

    def get_by_id(self, contact_id):
        self.cursor.execute("SELECT * FROM contacts WHERE id = %s", (contact_id,))
        return self.cursor.fetchone()

    def update(self, contact: Contact):
        sql = "UPDATE contacts SET name=%s, email=%s, phone=%s WHERE id=%s"
        values = (contact.name, contact.email, contact.phone, contact.id)
        self.cursor.execute(sql, values)
        self.conn.commit()

    def delete(self, contact_id):
        self.cursor.execute("DELETE FROM contacts WHERE id = %s", (contact_id,))
        self.conn.commit()
        