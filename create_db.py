import sqlite3

con = sqlite3.connect("my_database.db")
con.execute("CREATE TABLE IF NOT EXISTS users (id, name, email)")
con.execute(
    "INSERT INTO users VALUES(?, ?, ?)", ["eq2qsda2k4", "佐藤DB", "saito@example.com"]
)
con.execute(
    "INSERT INTO users VALUES(?, ?, ?)", ["49tj03ytiw", "佐藤DB", "sato@example.com"]
)
con.execute(
    "INSERT INTO users VALUES(?, ?, ?)", ["ejabty84js", "田中DB", "tanaka@example.com"]
)
con.commit()
con.close()
