# Pytest for Blood Donation Eligibility

from blood_donation import check_eligibility

def test_eligible_person():
    assert check_eligibility(25, 60) == "Eligible for blood donation"

def test_age_below_18():
    assert check_eligibility(17, 60) == "Not eligible for blood donation"

def test_age_above_65():
    assert check_eligibility(66, 60) == "Not eligible for blood donation"

def test_weight_below_50():
    assert check_eligibility(25, 45) == "Not eligible for blood donation"

def test_minimum_criteria():
    assert check_eligibility(18, 50) == "Eligible for blood donation"