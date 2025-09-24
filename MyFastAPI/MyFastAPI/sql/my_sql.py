from sqlite3 import connect

con = connect('hell_yeah.db')

cursor = con.cursor()

print(cursor.execute("SELECT * FROM genders").fetchall())
print(cursor.execute("""
INSERT INTO genders (name) VALUES
('vlad'),
('yebobo');
""").fetchall())
con.commit()
# cursor.execute("""
# CREATE TABLE genders (
# id INT PRIMARY KEY,
# name VARCHAR(50),
# created at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
# );
# """)


con.close()


