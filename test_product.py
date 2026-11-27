
from product import check_return_eligibility

def test_within_7_days():
    assert check_return_eligibility(5) == "Eligible for Return"

def test_exactly_7_days():
    assert check_return_eligibility(7) == "Eligible for Return"

def test_after_7_days():
    assert check_return_eligibility(8) == "Not Eligible for Return"

def test_zero_days():
    assert check_return_eligibility(0) == "Eligible for Return"
