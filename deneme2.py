import sqlite3
import random
from logic import F1db
a=F1db()

# Sürücüleri ve puanlarını degistirebilirsiniz
#a.new_driver("pilot ismi", puan)

# Kalan yarışları degistirebilirsiniz
#a.new_race("yaris adini girin ve "#" isaretini kaldirin")



points_for_positions = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]
num_simulations = 1000000

def run_simulation():
    drv=a.get_drivers()
    names = [d[0] for d in drv]
    base_points = {d[0]: d[1] for d in drv}
    b=a.get_remaining_races()
    races_list = [r[0] for r in b]

    champion_count = {name: 0 for name in names}

    for _ in range(num_simulations):
        pts = base_points.copy()
        for race in races_list:
            order = random.sample(names, len(names))
            for pos, driver in enumerate(order):
                if pos < len(points_for_positions):
                    pts[driver] += points_for_positions[pos]
        champ = max(pts, key=lambda n: pts[n])
        champion_count[champ] += 1

    print("\n2025 F1 Şampiyonluk Olasılıkları")
    for driver in names:
        prob = champion_count[driver] / num_simulations
        print(f"{driver}: %{prob*100:.2f}")

if __name__ == '__main__':
    run_simulation()
