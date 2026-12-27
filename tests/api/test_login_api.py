# -----------------------------
# API tests for ParaBank login
# -----------------------------

import pytest
from utils.api_client import ParaBankAPI
from config.config import VALID_USERNAME, VALID_PASSWORD, EXPECTED_FIRST_NAME, EXPECTED_LAST_NAME

# ----- Test 1: the happy path (correct login) -----
@pytest.mark.smoke # tag: quick critical check
@pytest.mark.api # tag: API test

# API login with valid username & password
def test_api_valid_login():
    
     # Create the helper (this runs its __init__ method)
    api = ParaBankAPI()
    
    # Log in with the correct username and password
    response = api.login(VALID_USERNAME, VALID_PASSWORD)
    
    # Check 1: the server said OK.
    # If it fails, also show what the server said, so we know WHY.
    assert response.status_code == 200, f"Login failed: {response.text}"
    
    # Turn the JSON reply into a Python dictionary, for example:
    # {"id": 39185, "firstName": "NADEEM", "lastName": "AMIR", ...}
    customer = response.json()
    
    #check 2: It returned the RIGHT Customer
    assert customer["firstName"] == EXPECTED_FIRST_NAME
    assert customer["lastName"] == EXPECTED_LAST_NAME
    
# ---------- Test 2: a negative test (wrong password) ----------
@pytest.mark.regression   # tag: part of the full regression suite
@pytest.mark.api
def test_api_login_with_wrong_password():

    api = ParaBankAPI()

    # Log in with the correct username but a WRONG password
    response = api.login(VALID_USERNAME, "wrong_password")

    # The login must NOT succeed.
    # "!=" means "is not equal to".
    assert response.status_code != 200