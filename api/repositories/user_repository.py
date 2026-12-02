"""Datenbankzugriffe fuer Benutzerkonten.

Chat-Nachrichten und Support-Anfragen des KI-Assistenten sollten spaeter in
einem eigenen Support-Repository verwaltet werden, nicht zusammen mit Kontodaten.
"""

from sqlalchemy.orm import Session

from ..models import User


def get_by_username(db: Session, username: str) -> User | None:
    """Sucht einen Benutzer anhand des Benutzernamens; liefert None, wenn keiner existiert."""
    return db.query(User).filter(User.username == username).first()


def create(db: Session, username: str, hashed_password: str) -> User:
    """Legt einen Benutzer mit bereits gehashtem Passwort an und liefert den gespeicherten Datensatz."""
    user = User(username=username, hashed_password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def delete(db: Session, user: User) -> None:
    """Loescht den uebergebenen Benutzer aus der Datenbank."""
    db.delete(user)
    db.commit()
