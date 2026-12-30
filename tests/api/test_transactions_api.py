# ------------------------------------------------------------
# API tests for money transactions: deposit, withdraw, transfer
# ------------------------------------------------------------

import pytest
from utils.api_client import ParaBankAPI
from config.config import VALID_USERNAME, VALID_PASSWORD

# Step 1: start the deposit test
# ---------- Test 1: Deposit money, balance goes up ----------
@pytest.mark.smoke
@pytest.mark.api
def test_api_deposit_increases_balance():
    
    # Create the helper (this runs its __init__ method)
    api = ParaBankAPI()
    
    # Log in with the correct username and password
    response = api.login(VALID_USERNAME, VALID_PASSWORD)
    
    # Check 1: the server said OK.
    # If it fails, also show what the server said, so we know WHY.
    assert response.status_code == 200, f"Login failed: {response.text}"

    # Turn the JSON reply into a Python dictionary, for example:
    # {"id": 39185, "firstName": "NADEEM", "lastName": "AMIR", ...}
    customer_id = response.json()["id"]
    print()
    print("Valued customer id is: ", customer_id)
    
    # Get the customer's accounts (the WHOLE reply)
    accounts_response = api.get_accounts(customer_id)
    print("Accounts Details:", accounts_response.text) 
       
    # check the ACCOUNTS reply (not the login reply)
    assert accounts_response.status_code == 200, f"Get accounts failed: {accounts_response.text}"

    # Turn the reply into a Python LIST
    accounts = accounts_response.json()
    
    # Make sure list is not empty
    assert len(accounts) > 0
    
    # Step 7: take the first account's ID
    account_id = accounts[0]["id"]
    
    # record the balance BEFORE the deposit
    before_response = api.get_account(account_id)
    balance_before = before_response.json()["balance"]
    print(f"Balance before: {balance_before}")
    
    # make the deposit
    deposit_amount = 100
    deposit_response = api.deposit(account_id, deposit_amount)
    assert deposit_response.status_code == 200, f"Get deposit failed: {deposit_response.text}"
    
    # record the balance AFTER the deposit
    after_response = api.get_account(account_id)
    balance_after = after_response.json()["balance"]
    print(f"Balance after: {balance_after}")
    
    # assert: the balance after equals the balance before plus the deposit amount
    assert balance_after == round(balance_before + deposit_amount, 2), f"Expected {balance_before} + {deposit_amount}, got {balance_after}"
