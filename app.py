import os

SOURCE_FILE = "test.py"

def get_data_for_n8n(user_instruction): # Added parameter
    if not os.path.exists(SOURCE_FILE):
        return {"error": "File not found"}

    with open(SOURCE_FILE, "r") as f:
        code_content = f.read()

    return {
        "code": code_content,
        "instruction": user_instruction, # Use the dynamic input
        "status": "active"
    }

def save_ai_response(new_code):
    OUTPUT_FILE = "test_ai.py"
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(str(new_code))
        f.flush() 
    print(f"✅ Success! AI version saved to {OUTPUT_FILE}")