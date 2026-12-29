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
    
# ---------- Test 3: Get  Customer Accounts ----------

@pytest.mark.smoke
@pytest.mark.api

def test_api_get_customer_accounts():
    
    api = ParaBankAPI()
    
    # Step 1: log in
    response = api.login(VALID_USERNAME, VALID_PASSWORD)
    assert response.status_code == 200, f"Login failed: {response.text}"            # ✅
    
    # Step 2: take ONLY the id out of the customer dictionary
    customer_id = response.json()["id"]
    print("Valued customer id is: ", customer_id)
    
    # Step 3: ask for this customer's accounts, and SAVE the reply
    accounts_response = api.get_accounts(customer_id)
    print(accounts_response.text) 
    
    # Step 4: check the ACCOUNTS reply (not the login reply)
    assert accounts_response.status_code == 200, f"Get accounts failed: {accounts_response.text}"
    
    # Step 5: turn the reply into a Python list of accounts
    accounts = accounts_response.json()
    assert len(accounts) > 0
    
    account_id = accounts[0]["id"]
    account_type = accounts[0]["type"]
    account_balance = accounts[0]["balance"]
        
    print(f"Account_id: {account_id}")
    print(f"Customer_id: {customer_id}")
    print(f"Account_type: {account_type}")
    print(f"Account_balance: {account_balance}")
    
    #STEP - 8
    # assert account_id == accounts[0]["id"]
    # if account_id == accounts[0]["id"]:
    #     print("AccountID in the reply equals to: ", account_id)
    # else:
    #     print("Maybe incorrect account_id found")
            
    #STEP - 9
    assert customer_id == accounts[0]["customerId"], f"Expected owner {customer_id}, got {accounts[0]['customerId']}"
    # if customer_id == accounts[0]["customerId"]:
    #     print("CustomerId in the reply equals to: ", customer_id)
    # else:
    #     print("Maybe incorrect customer_id found")
    
# ---------- Test 4: Get one account's details ----------
@pytest.mark.regression
@pytest.mark.api
def test_api_get_account_details():
    
    # Create the helper
    api = ParaBankAPI()
        
    # Step 1: Log in with VALID_USERNAME and VALID_PASSWORD
    response = api.login(VALID_USERNAME, VALID_PASSWORD)
    
    # Step 2: Check the login status code is 200
    assert response.status_code == 200, f"Login failed: {response.text}"  
 
    # Step 3: Get the customer ID
    customer_id = response.json()["id"]
    print("Valued customer id is: ", customer_id)
   
    # Step 4: get the customer's accounts
    accounts_response = api.get_accounts(customer_id)
    print(accounts_response.text) 
   
    # Step 5: check the ACCOUNTS reply (not the login reply)
    assert accounts_response.status_code == 200, f"Get accounts failed: {accounts_response.text}"
    
    # Step 6: Turn the reply into a list
    accounts = accounts_response.json()
    
    # Make sure list is not empty
    assert len(accounts) > 0
    
    # Step 7: take the first account's ID
    account_id = accounts[0]["id"]
    account_customer_id = accounts[0]["customerId"]
    account_type = accounts[0]["type"]
    account_balance = accounts[0]["balance"]
    
    # Step 8: call your new get_account method
    account_response = api.get_account(account_id)
    assert account_response.status_code == 200, f"Get account failed: {account_response.text}"
    
    # Step 9: Turn the reply into a dictionary
    account = account_response.json()
    
    assert account["id"] == account_id
    assert account["customerId"] == account_customer_id
    assert account["type"] == account_type
    assert account["balance"] == account_balance
    assert account["customerId"] == customer_id