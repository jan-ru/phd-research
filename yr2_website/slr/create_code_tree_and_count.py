import sqlite3
import argparse

def get_code_tree(db_path, show_occurrences=False):
    """
    Generate a hierarchical code tree from a QDA SQLite database.

    Args:
    db_path (str): Path to the SQLite database file.
    show_occurrences (bool): If True, include the number of occurrences for each code.

    Returns:
    list: A list of strings representing the hierarchical code tree.
    """
    # Connect to the SQLite database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    def get_subcategories(parent_id):
        """
        Fetch subcategories for a given parent category.

        Args:
        parent_id (int): ID of the parent category.

        Returns:
        list: A list of tuples containing (catid, name) for subcategories.
        """
        cursor.execute("""
            SELECT catid, name
            FROM code_cat
            WHERE supercatid = ?
            ORDER BY name
        """, (parent_id,))
        return cursor.fetchall()

    def get_codes(category_id):
        """
        Fetch codes for a given category, optionally including occurrence counts.

        Args:
        category_id (int): ID of the category.

        Returns:
        list: A list of codes (and their occurrence counts if show_occurrences is True).
        """
        if show_occurrences:
            cursor.execute("""
                SELECT code_name.name, COUNT(code_text.cid) as occurrences
                FROM code_name
                LEFT JOIN code_text ON code_name.cid = code_text.cid
                WHERE code_name.catid = ?
                GROUP BY code_name.cid
                ORDER BY code_name.name
            """, (category_id,))
            return cursor.fetchall()
        else:
            cursor.execute("""
                SELECT name
                FROM code_name
                WHERE catid = ?
                ORDER BY name
            """, (category_id,))
            return [code[0] for code in cursor.fetchall()]

    def build_tree(category_id, category_name, level=0):
        """
        Recursively build the tree structure for a given category.

        Args:
        category_id (int): ID of the category.
        category_name (str): Name of the category.
        level (int): Indentation level for the current category.

        Returns:
        list: A list of strings representing the tree structure for this category and its subcategories.
        """
        indent = "  " * level
        tree = [f"{indent}- {category_name}"]
        
        subcategories = get_subcategories(category_id)
        for subcat_id, subcat_name in subcategories:
            tree.extend(build_tree(subcat_id, subcat_name, level + 1))
        
        codes = get_codes(category_id)
        if codes:
            for code in codes:
                if show_occurrences:
                    tree.append(f"{indent}  - {code[0]} ({code[1]} occurrences)")
                else:
                    tree.append(f"{indent}  - {code}")
        
        return tree

    cursor.execute("""
        SELECT catid, name
        FROM code_cat
        WHERE supercatid IS NULL
        ORDER BY name
    """)
    root_categories = cursor.fetchall()

    result = ["# Code Tree\n"]
    for root_id, root_name in root_categories:
        result.extend(build_tree(root_id, root_name))
        result.append("")  # Add a blank line between root categories

    conn.close()
    return result

def main():
    """
    Main function to handle command-line arguments and execute the script.
    """
    parser = argparse.ArgumentParser(description="Generate a code tree from a QDA database.")
    parser.add_argument("db_path", help="Path to the SQLite database file")
    parser.add_argument("--show-occurrences", action="store_true", help="Show the number of occurrences for each code")
    args = parser.parse_args()

    tree_content = get_code_tree(args.db_path, args.show_occurrences)

    # Write to Markdown file
    with open('CodeTree.md', 'w', encoding='utf-8') as f:
        for line in tree_content:
            f.write(line + '\n')

    print("CodeTree.md has been created successfully.")

if __name__ == "__main__":
    main()
