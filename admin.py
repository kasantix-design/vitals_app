import sqlite3

DB_FILE = 'database.db'

def vis_brukere():
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()
    cur.execute("SELECT id, username FROM users")
    brukere = cur.fetchall()
    con.close()

    if brukere:
        print("🧑‍💻 Brukere i systemet:")
        for id, navn in brukere:
            print(f"  ID: {id}  |  E-post: {navn}")
    else:
        print("⚠️  Ingen brukere funnet.")

def vis_målinger(user_id):
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()
    cur.execute("""
        SELECT id, timestamp, systolic, diastolic, puls, map_val, note
        FROM readings WHERE user_id = ?
        ORDER BY timestamp DESC
    """, (user_id,))
    data = cur.fetchall()
    con.close()

    if data:
        print(f"📊 Målinger for bruker ID {user_id}:")
        for row in data:
            print(f"  ID {row[0]} | {row[1]} | SYS {row[2]} | DIA {row[3]} | PULS {row[4]} | MAP {row[5]} | Notat: {row[6]}")
    else:
        print(f"⚠️  Ingen målinger funnet for bruker ID {user_id}.")

def main():
    while True:
        print("\n🛠️ ADMIN VERKTØY")
        print("1. Vis brukere")
        print("2. Vis målinger for bruker-ID")
        print("3. Avslutt")

        valg = input("Velg et alternativ (1-3): ")

        if valg == '1':
            vis_brukere()
        elif valg == '2':
            try:
                user_id = int(input("Skriv inn bruker-ID: "))
                vis_målinger(user_id)
            except ValueError:
                print("⚠️  Ugyldig ID.")
        elif valg == '3':
            print("Avslutter.")
            break
        else:
            print("⚠️  Ugyldig valg.")

if __name__ == "__main__":
    main()
