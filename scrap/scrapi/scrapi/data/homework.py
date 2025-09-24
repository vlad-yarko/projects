from psycopg2 import connect


DBNAME = "lesson"
USER = "postgres"
PASSWORD = '1234'
HOST = "localhost"
PORT = 5432


def create_database():
    with connect(
        dbname=DBNAME,
        user=USER,
        password=PASSWORD,
        host=HOST,
        port=PORT
    ) as conn:
        with conn as cursor:
            cursor.execute('CREATE DATABASE lessons')
            conn.commit()


def create_tables():
    with connect(
            dbname=DBNAME,
            user=USER,
            password=PASSWORD,
            host=HOST,
            port=PORT
    ) as conn:
        with conn.cursor() as cursor:
            cursor.execute("""
CREATE TABLE users (
    id serial PRIMARY KEY,
    username TEXT NOT NULL
);
CREATE TABLE events (
    id serial PRIMARY KEY,
    event_name TEXT NOT NULL,
    tickets INT NOT NULL
);
CREATE TABLE tickets (
    id serial PRIMARY KEY,
    price INT,
    event_id INT,
    user_id INT,
    
    CONSTRAINT event_id_fk FOREIGN KEY(event_id) REFERENCES events(id),
    CONSTRAINT user_id_fk FOREIGN KEY(user_id) REFERENCES users(id)
)
""")
            conn.commit()


def insert_data():
    with connect(
            dbname=DBNAME,
            user=USER,
            password=PASSWORD,
            host=HOST,
            port=PORT
    ) as conn:
        with conn.cursor() as cursor:
            cursor.execute("""
INSERT INTO users (username) VALUES 
('afdsafs'),
('afdsafs'),
('afdsafs'),
('afdsafs'),
('afdsafs'),
('fadfa'),
('fadfa'),
('fadfa');

INSERT INTO events (event_name, tickets) VALUES
('dance', 3),
('music', 3),
('restaurant', 1),
('dance1', 1);

INSERT INTO tickets (price, event_id, user_id) VALUES
(600, 1, 1),
(400, 2, 2),
(400, 2, 2),
(1500, 3, 3),
(600, 4, 4),
(100, 1, 1),
(100, 1, 1),
(600, 2, 3);
""")
            conn.commit()


def select_data():
    with connect(
            dbname=DBNAME,
            user=USER,
            password=PASSWORD,
            host=HOST,
            port=PORT
    ) as conn:
        with conn.cursor() as cursor:
            data = []
            cursor.execute("""
SELECT event_name, username FROM tickets
INNER JOIN users ON users.id = tickets.user_id
INNER JOIN events ON events.id = tickets.event_id
""")
            data.append(
                cursor.fetchall()
            )
            cursor.execute("""
SELECT * FROM events
WHERE events.tickets > 5 
""")
            data.append(
                cursor.fetchall()
            )
            cursor.execute("""
SELECT username FROM tickets
INNER JOIN users ON tickets.user_id = users.id
WHERE tickets.price >= 500  
""")
            data.append(
                cursor.fetchall()
            )
            for i in data:
                print(i)


# create_database()
# create_tables()
# insert_data()
# select_data()
