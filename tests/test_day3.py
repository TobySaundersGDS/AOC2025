import sys
import os
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
import day3

def test_find_largest_joltage():
    data_day3 = open(str(Path(__file__).parent) + os.sep + 'data_day3','r')

    assert day3.find_largest_joltage(data_day3.read()) == 3121910778619