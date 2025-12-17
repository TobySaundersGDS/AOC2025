import sys
sys.path.append('..')
import day2

def test_find_bad_product_ids():
    data_day2 = open('data_day2','r')

    assert day2.find_bad_product_ids(data_day2.read()) == 1227775554

def test_find_all_bad_product_ids():
    data_day2 = open('data_day2','r')
    assert day2.find_bad_product_ids(data_day2.read()) == 4174379265