import sqlite3
import os

class F1db:
    def __init__(self, db_name='f1_2025.db'):
        new_db = not os.path.exists(db_name)  # bağlantıdan önce kontrol
        self.conn = sqlite3.connect(db_name)
        self.c = self.conn.cursor()
        if new_db:
            self.create_tables()
            self.default_insert()
    def create_tables(self):
        self.c.execute('''
        CREATE TABLE drivers (
            driver_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            current_points INTEGER
        )
        ''')

        self.c.execute('''
        CREATE TABLE remaining_races (
            race_id INTEGER PRIMARY KEY AUTOINCREMENT,
            race_name TEXT UNIQUE
        )
        ''')
    def default_insert(self):
        drivers_data = [
        ("Lando Norris", 390),
        ("Oscar Piastri", 366),
        ("Max Verstappen", 341),
        ("George Russell", 276),
        ("Charles Leclerc", 214),
        ("Lewis Hamilton", 148),
        ("Kimi Antonelli", 122),
        ("Alexander Albon", 73),
        ("Nico Hülkenberg", 43),
        ("Isack Hadjar", 43),
        ("Oliver Bearman", 40),
        ("Fernando Alonso", 40),
        ("Carlos Sainz", 38),
        ("Liam Lawson", 36),
        ("Lance Stroll", 32),
        ("Esteban Ocon", 30),        
        ("Yuki Tsunoda", 28),
        ("Pierre Gasly", 22),
        ("Gabriel Bortoleto", 19),
        ("Franco Colapinto", 0)
    ]

        races_data = [
            ("Las Vegas Grand Prix",),
            ("Qatar Grand Prix",),
            ("Abu Dhabi Grand Prix",)
        ]

        self.c.executemany('INSERT INTO drivers(name, current_points) VALUES (?, ?)', drivers_data)
        self.c.executemany('INSERT INTO remaining_races(race_name) VALUES (?)', races_data)
        self.conn.commit()


    def get_drivers(self):
        self.c.execute('SELECT name, current_points FROM drivers')
        return self.c.fetchall()
    def get_remaining_races(self):
        self.c.execute('SELECT race_name FROM   remaining_races')
        return self.c.fetchall()
    
    def new_driver(self, name, points):
        self.c.execute('INSERT INTO drivers(name, current_points) VALUES (?, ?)', (name, points))
        self.conn.commit()
    

if __name__ == '__main__':
    f1db = F1db()