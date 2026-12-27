# ------------------------------------------------------------ 
# # API smoke test: checks that the "posts" API works 
# ------------------------------------------------------------
import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Add tags like
@pytest.mark.smoke
@pytest.mark.api 

def test_get_api_post_return_200():
    
    # Send a GET request (meaning "give me data") to:
    #   https://jsonplaceholder.typicode.com/posts/1
    
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    
    # "assert" means "this MUST be true, otherwise the test FAILS".
    # 200 is the HTTP code for "OK, success".
    
    assert response.status_code == 200
    
    # response.json() turns the reply into a Python dictionary, e.g.
    #   {"userId": 1, "id": 1, "title": "...", "body": "..."}
    # ["id"] reads the value stored under the key "id".
    
    assert response.json()["id"] == 1