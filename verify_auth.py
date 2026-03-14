import requests
import sys

BASE_URL = "http://localhost:8000"

def test_auth():
    print("Testing /auth/signup...")
    signup_data = {
        "email": "verify@zasker.com",
        "password": "password123",
        "name": "Verify User",
        "role": "solver"
    }
    try:
        r = requests.post(f"{BASE_URL}/auth/signup", json=signup_data)
        if r.status_code in [200, 201]:
            print("Signup successful!")
        else:
            print(f"Signup failed: {r.status_code} - {r.text}")
            if r.status_code == 400 and "already exists" in r.text:
                print("User already exists, proceeding to login test.")
            else:
                return

        print("\nTesting /auth/login...")
        login_data = {
            "email": "verify@zasker.com",
            "password": "password123"
        }
        r = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        if r.status_code == 200:
            print("Login successful!")
            print(f"Token: {r.json()['access_token'][:20]}...")
        else:
            print(f"Login failed: {r.status_code} - {r.text}")
    except Exception as e:
        print(f"Error during verification: {e}")

if __name__ == "__main__":
    test_auth()
