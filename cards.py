"""Operations for cards."""
import db


def get_cards(deck_id):
    """Return all cards belonging to a deck."""
    sql = """SELECT id, card_name, quantity
             FROM deck_cards
             WHERE deck_id = ?"""
    return db.query(sql, [deck_id])

def add_card(deck_id, card_name, quantity):
    """Add a card to a deck."""
    sql = """SELECT id, quantity FROM deck_cards
             WHERE deck_id = ? AND LOWER(card_name) = LOWER(?)"""
    result = db.query(sql, [deck_id, card_name])

    if result:
        card_id = result[0]["id"]
        new_quantity = result[0]["quantity"] + quantity

        if new_quantity > 99:
            return False

        update_card_quantity(card_id, new_quantity)
        return True

    sql = """INSERT INTO deck_cards (deck_id, card_name, quantity)
             VALUES (?, ?, ?)"""
    db.execute(sql, [deck_id, card_name, quantity])
    return True

def update_card(card_id, card_name, quantity):
    """Update a card's name and quantity."""
    sql = """UPDATE deck_cards
             SET card_name = ?, quantity = ?
             WHERE id = ?"""
    db.execute(sql, [card_name, quantity, card_id])

def update_card_quantity(card_id, quantity):
    """Update a card's quantity."""
    sql = """UPDATE deck_cards SET quantity = ?
             WHERE id = ?"""
    db.execute(sql, [quantity, card_id])

def remove_card(card_id):
    """Delete a card from a deck."""
    sql = "DELETE FROM deck_cards WHERE id = ?"
    db.execute(sql, [card_id])
