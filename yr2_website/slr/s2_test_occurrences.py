import sqlite3
import argparse

def get_codes(db_path, category_id):
    """
    Fetch codes for a given category, including occurrence counts.

    Args:
    db_path (str): Path to the SQLite database file.
    category_id (int): ID of the category.

    Returns:
    list: A list of tuples containing (code_name, occurrences) for the given category.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT code_name.name, COUNT(code_text.cid) as occurrences
        FROM code_name
        LEFT JOIN code_text ON code_name.cid = code_text.cid
        WHERE code_name.catid = ?
        GROUP BY code_name.cid
        ORDER BY code_name.name
    """, (category_id,))
    codes = cursor.fetchall()

    conn.close()
    return codes

def main():
    parser = argparse.ArgumentParser(description="Test the get_codes function (always showing occurrences).")
    parser.add_argument("db_path", help="Path to the SQLite database file")
    parser.add_argument("category_id", type=int, help="ID of the category to fetch codes for")
    args = parser.parse_args()

    codes = get_codes(args.db_path, args.category_id)

    print(f"Codes and occurrences for category ID {args.category_id}:")
    for code, occurrences in codes:
        print(f"- {code}: {occurrences} occurrences")

if __name__ == "__main__":
    main()