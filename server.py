import requests
import subprocess
import app 
import os

# webhook 0
# url = "http://localhost:5678/webhook-test/fa40a01c-f9a2-4921-86d4-10091102dafe"
#production
url = " http://localhost:5678/webhook/c585a06c-603b-498c-a8de-74536e8b4f12"
# webhoook 1
# url = "http://localhost:5678/webhook-test/c585a06c-603b-498c-a8de-74536e8b4f12"

# 1. Ask the user for instructions via the terminal
print("\n--- AI Code Editor ---")
user_prompt = input("What changes should I make to the code? \n> ")

if not user_prompt.strip():
    print("❌ Instruction cannot be empty. Exiting...")
    exit()

# 2. Pass that input to the app function
data = app.get_data_for_n8n(user_prompt)

if "error" in data:
    print(f"Error: {data['error']}")
else:
    print("\nSending code and your instructions to n8n...")
    response = requests.post(url, json=data)

    if response.status_code == 200:
        result = response.json()
        
        # Standardize n8n response handling
        try:
            if isinstance(result, list) and len(result) > 0:
                target = result[0].get("json", result[0])
                new_code = target.get("formatted_code")
            else:
                new_code = result.get("formatted_code")
        except Exception:
            new_code = None

        if new_code:
            app.save_ai_response(new_code)
            
            original = os.path.abspath("test.py")
            ai_version = os.path.abspath("test_ai.py")
            
            print("Opening diff viewer...")
            subprocess.run(['code', '--diff', original, ai_version], shell=True)
        else:
            print("❌ The AI returned an empty string or 'formatted_code' is missing!")
    else:
        print(f"❌ HTTP Error {response.status_code}")