import sqlite3
import pytest
from db import save_user


@pytest.fixture
def memory_db(mocker):
    # Crée une vraie base en mémoire et prépare la table users
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (name TEXT, age INTEGER)")

    # Redirige sqlite3.connect("users.db") vers cette base en mémoire
    mocker.patch("sqlite3.connect", return_value=conn)
    yield conn
    conn.close()


def test_save_user_in_memory(memory_db):
    save_user("Stephane", 28)

    row = memory_db.execute("SELECT name, age FROM users").fetchone()
    assert row == ("Stephane", 28)

"""
En pratique, on utilise souvent un mock pour un test unitaire rapide centré sur la logique d'appel, 
et :memory: (ou une base de test jetable) quand on veut valider que les requêtes SQL fonctionnent vraiment ensemble.
"""
