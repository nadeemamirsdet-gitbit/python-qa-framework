# ------------------------------------------------------------
# config.py: ONE place for all addresses and test logins
# ------------------------------------------------------------
# If ParaBank moves to a new address, or we test a different
# environment (QA, staging), we change it HERE only.
# Every test reads from this file, so no test needs editing.

# The ParaBank website (used by UI tests, in Part B)
BASE_URL = "http://localhost:3000/parabank"

# The ParaBank REST API: the website address + "/services/bank"
# The f"..." puts BASE_URL inside the text, so we don't type it twice.
API_BASE_URL = f"{BASE_URL}/services/bank"

# ParaBank's built-in demo customer (John Smith).
# These are public demo values shown on ParaBank's own pages.
VALID_USERNAME = "nadeem_qa_2026"
VALID_PASSWORD = "Ap!Dem0Test"
EXPECTED_FIRST_NAME = "NADEEM"        # the first name you typed in the form
EXPECTED_LAST_NAME = "AMIR"           # the last name you typed in the form

# How many seconds to wait for the server before giving up
TIMEOUT = 10