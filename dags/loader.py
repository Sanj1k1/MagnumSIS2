import sqlite3
import pandas as pd
def load_data(input_csv: str, output_db: str):
    #3. Saving the processed dataset into a SQLite3 table
    # Create in-memory database

    df = pd.read_csv(input_csv)
    conn = sqlite3.connect(output_db)
    cursor = conn.cursor()

    create_stmt = """
    CREATE TABLE IF NOT EXISTS discounts (
        id INTEGER PRIMARY KEY,
        category TEXT,
        name TEXT,
        old_price INTEGER,
        price INTEGER
    );
    """
    cursor.executescript(create_stmt)
    df.to_sql("discounts", conn, if_exists="append", index=False)
    conn.commit()
    conn.close()
    print("Tables created successfully!")
    print("Data loaded successfully into SQLite!")