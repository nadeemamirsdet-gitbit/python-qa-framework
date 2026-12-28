# ---------------------------------------------------------------------------
# API status-code tests: ParaBank's error responses (200, 400, 401, 404, 405)
# ---------------------------------------------------------------------------
import pytest
import requests
from utils.api_client import ParaBankAPI
from config.config import BASE_URL, API_BASE_URL, VALID_USERNAME, VALID_PASSWORD, TIMEOUT

# ----- Test 1: HTTP STATUS CODE - 200 (correct login) -----
@pytest.mark.smoke # tag: quick critical check
@pytest.mark.api # tag: API test
def  test_api_httpCode_200():
    
    # Create the helper (this runs its __init__ method)
    api = ParaBankAPI()
    
    # Log in with the correct username and password
    response = api.login(VALID_USERNAME, VALID_PASSWORD)
    
    # Check 1: the server said OK.
    # If it fails, also show what the server said, so we know WHY.
    assert response.status_code == 200, f"Login failed: {response.text}"


# ----- Test 2: HTTP STATUS CODE - 400 (Bad Request) -----
@pytest.mark.smoke # tag: quick critical check
@pytest.mark.api # tag: API test
def test_api_httpCode_400():
    
    # 400 Bad Request: ParaBank returns 400 (not 401) for a wrong login
    
    api = ParaBankAPI()
    
    # Log in with the incorrect username and password
    response = api.login("wrong_username", "wrong_password")
    print(f"Status: {response.status_code} {response.reason} | Body: {response.text}")
    assert response.status_code == 400, f"Expected 400 for wrong username & password, got {response.status_code}: {response.text}"
    
    # Log in with the incorrect password but correct username
    response = api.login(VALID_USERNAME, "wrong_password")
    print(f"Status: {response.status_code} {response.reason} | Body: {response.text}")
    assert response.status_code == 400, f"Expected 400 for wrong password, got {response.status_code}: {response.text}"
    
     # Log in with the correct password but incorrect username
    response = api.login("wrong_username", VALID_PASSWORD)
    print(f"Status: {response.status_code} {response.reason} | Body: {response.text}")
    assert response.status_code == 400, f"Expected 400 for wrong username, got {response.status_code}: {response.text}"


# ----- Test 3: HTTP 404 - login with missing password -----
@pytest.mark.smoke # tag: quick critical check
@pytest.mark.api # tag: API test
# Missing password: the URL has no password part, so ParaBank returns 404 (no matching endpoint)
def test_api_login_missing_password_returns_404():
    
      
    # Missing password: send the request with ONLY the username in the URL
    response = requests.get(f"{API_BASE_URL}/login/{VALID_USERNAME}", timeout=TIMEOUT)
    print(f"Status: {response.status_code} {response.reason} | Body: {response.text}")
    assert response.status_code == 404, f"Expected 404 for missing password, got {response.status_code}: {response.text}"
    

# ----- Test 4: HTTP Status 404 – Not Found -----
@pytest.mark.smoke # tag: quick critical check
@pytest.mark.api # tag: API test
# Sending bad or incorrect server request or URL
def test_api_invalid_server_request_404():
    
    # HTTP 404 Not Found: the server is up, but nothing exists at this address
      
    url = f"{API_BASE_URL}/doesnotexist"
    # Bad URL
    response = requests.get(f"{url}", timeout=TIMEOUT)
    print(f"Status: {response.status_code} {response.reason} | Body: {response.text}")
    assert response.status_code == 404, f"Expected 404 for unknown address, got {response.status_code}: {response.text}" 


# ----- Test 5: HTTP 401 Unauthorized - protected path, no login -----
@pytest.mark.regression
@pytest.mark.api
def test_api_protected_path_without_login_returns_401():
    

    # 401 Unauthorized: ParaBank's protected path (/services_proxy/...)
    # needs login details. Here we send NONE.

    api = ParaBankAPI()

    # Step 1: log in through the normal API, only to find our customer_id
    login_response = api.login(VALID_USERNAME, VALID_PASSWORD)
    customer_id = login_response.json()["id"]

    # Step 2: build the PROTECTED address for this customer's accounts
    url = f"{BASE_URL}/services_proxy/bank/customers/{customer_id}/accounts"

    # Step 3: call it WITHOUT any login details
    response = requests.get(url, timeout=TIMEOUT)
    print(f"Status: {response.status_code} {response.reason} | Body: {response.text}")

    # Step 4: ParaBank must refuse: 401
    assert response.status_code == 401, f"Expected 401 with no login, got {response.status_code}: {response.text}"


# ----- Test 6: HTTP 401 Unauthorized - protected path, wrong password -----
@pytest.mark.regression
@pytest.mark.api
def test_api_protected_path_wrong_password_returns_401():

    # 401 Unauthorized: we DO send login details,
    # but the password is wrong.

    api = ParaBankAPI()

    login_response = api.login(VALID_USERNAME, VALID_PASSWORD)
    customer_id = login_response.json()["id"]

    url = f"{BASE_URL}/services_proxy/bank/customers/{customer_id}/accounts"

    # auth=(username, password) sends the login details in an
    # "Authorization" header (this is called Basic authentication).
    # We send the right username but a WRONG password.
    response = requests.get(url, auth=(VALID_USERNAME, "wrong_password"), timeout=TIMEOUT)
    print(f"Status: {response.status_code} {response.reason} | Body: {response.text}")

    assert response.status_code == 401, f"Expected 401 with wrong password, got {response.status_code}: {response.text}"
    

# ----- Test 7: HTTP 200 OK - protected path, correct password -----
@pytest.mark.smoke
@pytest.mark.api
def test_api_protected_path_correct_password_returns_200():

    # The POSITIVE partner of Tests 5 and 6:
    # with the CORRECT login details, the protected path must work.

    api = ParaBankAPI()

    # Step 1: log in through the normal API, only to find our customer_id
    login_response = api.login(VALID_USERNAME, VALID_PASSWORD)
    customer_id = login_response.json()["id"]
    
    # Step 2: build the PROTECTED address for this customer's accounts
    url = f"{BASE_URL}/services_proxy/bank/customers/{customer_id}/accounts"

    # Step 3: call it WITH the correct username AND password
    response = requests.get(url, auth=(VALID_USERNAME, VALID_PASSWORD), timeout=TIMEOUT)
    print(f"Status: {response.status_code} {response.reason} | Body: {response.text}")

    # Step 4: ParaBank must accept it: 200
    assert response.status_code == 200, f"Expected 200 with correct password, got {response.status_code}: {response.text}"
    

# ----- Test 8: HTTP 405 Method Not Allowed - POST on login -----
@pytest.mark.regression
@pytest.mark.api
def test_api_login_with_post_returns_405():
         
    # Step-3
    response = requests.post(f"{API_BASE_URL}/login/{VALID_USERNAME}/{VALID_PASSWORD}", timeout=TIMEOUT)
    print(f"Status: {response.status_code} {response.reason} | Body: {response.text}")
    
    assert response.status_code == 405, f"Expected 405 for POST on login, got {response.status_code}: {response.text}"
    
    
    
    