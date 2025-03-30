import requests
import time
import json
from pprint import pprint

def safe_simulation():
    print("\n🔒 Ethical WhatsApp Monitoring Simulation")
    print("=====================================")
    
    steps = [
        ("Initializing simulation...", 1),
        ("Generating mock data...", 2),
        ("Connecting to training server...", 1)
    ]
    
    # Simulate malware steps
    for text, duration in steps:
        print(f"\n🔧 {text}")
        time.sleep(duration)
    
    try:
        response = requests.get("http://localhost:5000/api/data", timeout=5)
        data = response.json()
        
        print("\n📦 Received Training Data:")
        pprint(data)
        
        print("\n📝 Sample Message Captured:")
        print(f"From: {data['data']['messages'][0]['from']}")
        print(f"Text: {data['data']['messages'][0]['text']}")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Server not running. Please start server.py first")
    except Exception as e:
        print(f"\n⚠ Simulation error: {str(e)}")

if __name__ == '__main__':
    safe_simulation()
    print("\n🏁 Simulation complete. No real data was accessed.")