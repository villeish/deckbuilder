"""Generate test data for the database."""
import sqlite3

db = sqlite3.connect("database.db")
db.execute("PRAGMA foreign_keys = ON")

db.execute("DELETE FROM comments")
db.execute("DELETE FROM deck_cards")
db.execute("DELETE FROM deck_tags")
db.execute("DELETE FROM decks")
db.execute("DELETE FROM users")

USER_COUNT = 100
DECK_COUNT = 10**4

for i in range(1, USER_COUNT + 1):
    db.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        ["user" + str(i), "test"]
    )

for i in range(1, DECK_COUNT + 1):
    user_id = (i - 1) % USER_COUNT + 1
    db.execute(
        """INSERT INTO decks (name, description, user_id)
           VALUES (?, ?, ?)""",
        ["deck" + str(i), "Test deck", user_id]
    )

db.commit()
db.close()
