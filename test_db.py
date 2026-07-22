from sqlalchemy import text
from app.db.database import engine

def test_connection():
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print("Connected with database")
            print(result.all())
    except Exception as e:
        print(f"Something went wrong: {e}")
if __name__ == "__main__":
    test_connection()