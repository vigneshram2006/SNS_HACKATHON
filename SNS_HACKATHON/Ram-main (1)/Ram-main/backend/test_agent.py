import requests
import json

url = "http://localhost:8000/agent/chat"

def test_chat(message):
    print(f"\nUser: {message}")
    try:
        response = requests.post(url, json={"message": message})
        if response.status_code == 200:
            data = response.json()
            print(f"Agent ({data.get('data_source', 'Direct')}): {data['answer']}")
            if data.get('key_points'):
                print(f"Key Points: {data['key_points']}")
        else:
            print(f"Error {response.status_code}: {response.text}")
    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    test_chat("Hello, who are you?")
    test_chat("Show me my recent transactions.")
    test_chat("How much did I spend on Food last month?")
    test_chat("Give me some financial advice based on my spending.")
