import sys

import app.clients.models
import app.couriers.models
from app.auth.models import GESTIONNAIRE, User
from app.auth.repository import UserRepository
from app.core.database import SessionLocal
from app.core.security import hash_password


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python -m app.auth.create_manager <email> <password>")
        sys.exit(1)

    email, password = sys.argv[1], sys.argv[2]
    db = SessionLocal()
    try:
        users = UserRepository(db)
        if users.get_by_email(email):
            print(f"{email} already exists")
            sys.exit(1)
        users.create(User(email=email, hashed_password=hash_password(password), role=GESTIONNAIRE))
        print(f"Manager {email} created")
    finally:
        db.close()


if __name__ == "__main__":
    main()
