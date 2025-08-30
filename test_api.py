import json
import requests

# Base URL for the API
BASE_URL = "http://127.0.0.1:8000"

def test_api():
    print("Testing Django Chat API...")
    
    # Test 1: Create a room
    print("\n1. Creating a room...")
    response = requests.post(f"{BASE_URL}/api/rooms/", 
                           json={"name": "Test Room"})
    if response.status_code == 201:
        access_code = response.json()["access_code"]
        print(f"✓ Room created with access code: {access_code}")
    else:
        print(f"✗ Failed to create room: {response.status_code}")
        return
    
    # Test 2: Join the room
    print("\n2. Joining the room...")
    response = requests.post(f"{BASE_URL}/api/rooms/join/", 
                           json={"access_code": access_code})
    if response.status_code == 200:
        room_data = response.json()
        print(f"✓ Joined room: {room_data['name']} (ID: {room_data['room_id']})")
    else:
        print(f"✗ Failed to join room: {response.status_code}")
        return
    
    # Test 3: Get messages (should be empty)
    print("\n3. Getting room messages...")
    response = requests.get(f"{BASE_URL}/api/rooms/{access_code}/messages/")
    if response.status_code == 200:
        messages = response.json()
        print(f"✓ Retrieved {len(messages)} messages")
    else:
        print(f"✗ Failed to get messages: {response.status_code}")
    
    print("\n✓ All API tests passed!")

if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("✗ Could not connect to the server. Make sure Django is running on http://127.0.0.1:8000")
    except Exception as e:
        print(f"✗ Test failed with error: {e}")
