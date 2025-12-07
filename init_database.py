"""
Initialize the database with concepts and problems
"""

from database.models import init_db

if __name__ == '__main__':
    print("Initializing database...")
    init_db()
    print("Database initialization complete!")
    print("\nDatabase contains:")
    print("- 6 core concepts")
    print("- 400 problems (150 easy, 200 medium, 50 hard)")

