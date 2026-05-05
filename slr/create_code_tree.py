import sqlite3

def get_code_tree(db_path):
    # Connect to the SQLite database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    def get_subcategories(parent_id):
        cursor.execute("""
            SELECT catid, name
            FROM code_cat
            WHERE supercatid = ?
            ORDER BY name
        """, (parent_id,))
        return cursor.fetchall()

    def get_codes(category_id):
        cursor.execute("""
            SELECT name
            FROM code_name
            WHERE catid = ?
            ORDER BY name
        """, (category_id,))
        return [code[0] for code in cursor.fetchall()]

    def build_tree(category_id, category_name, level=0):
        indent = "  " * level
        tree = [f"{indent}- {category_name}"]
        
        subcategories = get_subcategories(category_id)
        for subcat_id, subcat_name in subcategories:
            tree.extend(build_tree(subcat_id, subcat_name, level + 1))
        
        codes = get_codes(category_id)
        if codes:
            for code in codes:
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

# Usage
db_path = '../../litreview/bpm4rc.qda/data.qda'  # Points to life database
tree_content = get_code_tree(db_path)

# Write to Markdown file
with open('CodeTree.md', 'w', encoding='utf-8') as f:
    for line in tree_content:
        f.write(line + '\n')

print("CodeTree.md has been created successfully.")