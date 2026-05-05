-- QUALCODER CUSTOM QUERY
-- LIST OF CATEGORIED CODES IN THE SQLITE database
-- QUERY RESULT FROM CLAUDE SONNET 3.5

-- Create the category hierarchy using a recursive CTE

WITH RECURSIVE category_tree AS (

    -- Base case: selecting root categories (those without a parent)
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

    -- Recursive case: select child categories and build the path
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

-- Join the hierarchical categories with the code names 
SELECT
  CASE
    WHEN cn.name IS NULL THEN SUBSTR(' ' * (ct.level - 1) || '- ' || ct.name, 1, ct.level)
    ELSE SUBSTR(' ' * ct.level || '- code: ' || cn.name, 1, ct.level + 8)
  END AS formatted_output
FROM CategoryTree ct
LEFT JOIN code_name cn ON ct.catid = cn.catid
ORDER BY ct.path, cn.name;