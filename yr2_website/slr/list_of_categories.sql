-- QUALCODER CUSTOM QUERY
-- LIST OF CATEGORIES IN THE SQLITE database
-- QUERY RESULT FROM CLAUDE SONNET 3.5


WITH RECURSIVE category_tree AS (
    SELECT 
        catid, 
        name, 
        supercatid, 
        0 AS level, 
        name AS path
    FROM 
        code_cat
    WHERE 
        supercatid IS NULL
    
    UNION ALL
    
    SELECT 
        c.catid, 
        c.name, 
        c.supercatid, 
        ct.level + 1, 
        ct.path || ' > ' || c.name
    FROM 
        code_cat c
    JOIN 
        category_tree ct ON c.supercatid = ct.catid
)
SELECT 
    substr('                    ', 1, level*2) || '- ' || name AS markdown_line
FROM 
    category_tree
ORDER BY 
    path;