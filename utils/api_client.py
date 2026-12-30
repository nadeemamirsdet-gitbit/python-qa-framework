# ------------------------------------------------------------
# api_client.py: a helper that sends requests to ParaBank's API
# ------------------------------------------------------------
# Tests call simple methods like api.login("john", "demo")
# instead of building web addresses and headers themselves.

import requests   # the library that sends HTTP requests

# Bring in our settings from config\config.py
from config.config import API_BASE_URL, TIMEOUT


# A "class" is a blueprint that groups related code together.
# This class holds everything needed to talk to the ParaBank API.
class ParaBankAPI:

    # __init__ runs automatically when we create the helper:
    #   api = ParaBankAPI()
    # "self" means "this helper object itself".
    def __init__(self):

        # Save the API address inside the helper
        self.base_url = API_BASE_URL

        # Headers are extra information sent with every request.
        # "Accept: application/json" tells ParaBank:
        #   "please answer in JSON".
        # Without it, ParaBank answers in XML, which is harder to read.
        self.headers = {"Accept": "application/json"}

    # A method = a function that belongs to the class.
    # This one logs in and returns the server's full reply.
    def login(self, username, password):

        # Build the full address, for example:
        # https://parabank.parasoft.com/parabank/services/bank/login/john/demo
        url = f"{self.base_url}/login/{username}/{password}"

        # Send a GET request with our headers and timeout
        response = requests.get(url, headers=self.headers, timeout=TIMEOUT)

        # Give the reply back to the test, so the test can check it
        return response
    
    def get_accounts(self, customer_id):
        
        # Step 1: build the full address, for example:
        url = f"{self.base_url}/customers/{customer_id}/accounts"
        
        # Step 2: ask ParaBank (same line as in login)
        response = requests.get(url, headers=self.headers, timeout=TIMEOUT)
        
        # Step 3: give the reply back to the test
        return response
    
    #Step 5: start the new method
    def get_account(self, account_id):
        
        # Step 6: build the URL
        url = f"{self.base_url}/accounts/{account_id}"
        
        # Step 7: send the request
        response = requests.get(url, headers=self.headers, timeout=TIMEOUT)
        
        #Step 8: return the reply
        return response
    
    def deposit(self, account_id, amount):
             
        url = f"{self.base_url}/deposit"
        
        # Step 1: build the query parameters (next line)
        params = {"accountId": account_id, "amount": amount}
        
        # Step 2: send the POST request (next line)
        response = requests.post(url, params=params, headers=self.headers, timeout=TIMEOUT)
        
        # Step 3: return the reply (last line of the method)
        return response