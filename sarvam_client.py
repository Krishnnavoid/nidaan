
workspace
Nidaan-RAG.zip

sarvam_clie
nt.py
    Quick test helper function for verifying connectivity to Sarvam AI.
    
    Returns a dict with 'status', 'response', 'model', and optional 'error'.
    """
    try:
        reply = chat_completion(
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return {
            "status": "success",
            "model": DEFAULT_CHAT_MODEL,
            "prompt": prompt,
            "response": reply,
        }
    except Exception as e:
        return {
            "status": "error",
            "model": DEFAULT_CHAT_MODEL,
            "prompt": prompt,
            "error": str(e),
        }


if __name__ == "__main__":
    import sys
    # Fix Windows console encoding for Hindi/emoji output
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print("Testing Sarvam AI Connection...")
    result = test_sarvam_chat()
    if result["status"] == "success":
        print("[SUCCESS] Connected to Sarvam AI successfully!")
        print(f"Model: {result['model']}")
        print(f"Response: {result['response']}")
    else:
        print("[ERROR] Could not connect to Sarvam AI.")
        print(f"Details: {result['error']}")


Filter files
