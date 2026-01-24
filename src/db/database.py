import sqlite3 

connection = sqlite3.connect("database.db")
cursor = connection.cursor()



cursor.execute("""
            CREATE TABLE IF NOT EXISTS main(
            id INT PRIMARY KEY ,
            username TEXT NOT NULL ,
            sc INT NOT NULL)
        """)