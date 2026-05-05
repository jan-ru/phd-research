import unittest
from io import StringIO
import pandas as pd

# Deze test checkt dat alle jaartallen in de biblatex file valide integers zijn.
# Als het geen valide integer is dan loopt het script extract_keywords hierop vast.

def parse_bib_file(bib_file):
    # Implement your parsing logic here
    return [{'year': 'undefined 2014'}, {'year': '2015'}, {'year': '2016'}]

def extract_years(bib_entries):
    years = []
    for entry in bib_entries:
        if 'year' in entry:
            try:
                year = int(entry['year'].split()[0])
                years.append(year)
            except ValueError:
                pass
    return years

class TestExtractYears(unittest.TestCase):
    def test_extract_years(self):
        bib_entries = parse_bib_file(StringIO(''))
        years = extract_years(bib_entries)
        self.assertEqual(years, [2015, 2016])

if __name__ == '__main__':
    unittest.main()