import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))
from finance import calculate_total, calculate_average, filter_by_type, validate_amount, get_category_total

def test_total(): assert calculate_total([100,200,300])==600
def test_total_empty(): assert calculate_total([])==0
def test_total_negative(): assert calculate_total([100,-50,200])==300
def test_total_none(): assert calculate_total([100,None,200])==300
def test_average(): assert calculate_average([100,200,300])==200
def test_average_empty(): assert calculate_average([])==0
def test_average_invalid(): assert calculate_average([-100,None])==0
def test_filter(): assert len(filter_by_type([{"type":"Income"},{"type":"Expense"}],"Income"))==1
def test_filter_empty(): assert filter_by_type([],"Income")==[]
def test_validate_true(): assert validate_amount(500)==True
def test_validate_negative(): assert validate_amount(-100)==False
def test_validate_none(): assert validate_amount(None)==False
def test_validate_zero(): assert validate_amount(0)==False
def test_category_total():
    records=[{"category":"Food","amount":100},{"category":"Food","amount":200},{"category":"Travel","amount":500}]
    assert get_category_total(records,"Food")==300
def test_category_empty(): assert get_category_total([],"Food")==0
