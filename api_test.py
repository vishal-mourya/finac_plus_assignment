import requests
import json
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class APITest:
    def __init__(self, use_reqres=False):
        if use_reqres:
            self.base_url = "https://reqres.in/api"
            self.api_name = "ReqRes"
        else:
            self.base_url = "https://jsonplaceholder.typicode.com"
            self.api_name = "JSONPlaceholder"
        
        self.user_id = None
        self.session = requests.Session()
        self.session.verify = False
        
    def run(self):
        print("=" * 60)
        print(f"API Automation Test ({self.api_name})")
        print("=" * 60)
        
        print("\nStep 1: Creating a new user")
        self.create_user()
        
        print("\nStep 2: Getting user details")
        self.get_user()
        
        print("\nStep 3: Updating user's name")
        self.update_user()
        
        print("\n" + "=" * 60)
        print("✓ All API tests completed successfully!")
        print("=" * 60)
    
    def create_user(self):
        url = f"{self.base_url}/users"
        
        payload = {
            "name": "Vishal Mourya",
            "job": "QA Automation Engineer"
        }
        
        response = self.session.post(url, json=payload)
        
        print(f"   URL: {url}")
        print(f"   Method: POST")
        print(f"   Payload: {json.dumps(payload, indent=6)}")
        print(f"   Status Code: {response.status_code}")
        
        assert response.status_code == 201, f"Expected 201, got {response.status_code}"
        print("   ✓ Status code validation: PASSED (201 Created)")
        
        response_data = response.json()
        self.user_id = response_data.get('id')
        
        print(f"   Response: {json.dumps(response_data, indent=6)}")
        print(f"   ✓ User created successfully")
        print(f"   ✓ User ID stored: {self.user_id}")
        
        assert 'name' in response_data and response_data['name'] == payload['name']
        print("   ✓ Response validation: PASSED")
    
    def get_user(self):
        user_id = 2
        url = f"{self.base_url}/users/{user_id}"
        
        response = self.session.get(url)
        
        print(f"   URL: {url}")
        print(f"   Method: GET")
        print(f"   Status Code: {response.status_code}")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        print("   ✓ Status code validation: PASSED (200 OK)")
        
        response_data = response.json()
        
        if 'data' in response_data:
            user_data = response_data['data']
        else:
            user_data = response_data
        
        print(f"   Response: {json.dumps(response_data, indent=6)}")
        
        assert user_data.get('id') == user_id
        print(f"   ✓ User ID validation: PASSED (ID: {user_data.get('id')})")
        print(f"   ✓ User details retrieved successfully")
        
        if 'name' in user_data:
            print(f"      - Name: {user_data.get('name')}")
        if 'email' in user_data:
            print(f"      - Email: {user_data.get('email')}")
    
    def update_user(self):
        user_id = 2
        url = f"{self.base_url}/users/{user_id}"
        
        payload = {
            "name": "Vishal Mourya Updated",
            "job": "Senior QA Automation Engineer"
        }
        
        response = self.session.put(url, json=payload)
        
        print(f"   URL: {url}")
        print(f"   Method: PUT")
        print(f"   Payload: {json.dumps(payload, indent=6)}")
        print(f"   Status Code: {response.status_code}")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        print("   ✓ Status code validation: PASSED (200 OK)")
        
        response_data = response.json()
        
        print(f"   Response: {json.dumps(response_data, indent=6)}")
        
        assert response_data.get('name') == payload['name']
        print("   ✓ Name update validation: PASSED")
        print(f"   ✓ Updated Name: {response_data.get('name')}")
        print(f"   ✓ Updated Job: {response_data.get('job')}")
        
        if response_data.get('updatedAt'):
            print(f"   ✓ Updated At: {response_data.get('updatedAt')}")


if __name__ == "__main__":
    try:
        print("Attempting to use ReqRes API...")
        test = APITest(use_reqres=True)
        test.run()
    except Exception as e:
        print(f"\nReqRes API failed (possibly blocked by network): {str(e)}")
        print("\nFalling back to JSONPlaceholder API...")
        print()
        test = APITest(use_reqres=False)
        test.run()
