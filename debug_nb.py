import sys
import os
from notebooklm_mcp.api_client import NotebookLMClient
from notebooklm_mcp.auth import load_cached_tokens

def main():
    try:
        cached = load_cached_tokens()
        if not cached:
            print("No cached tokens found")
            return
        
        client = NotebookLMClient(
            cookies=cached.cookies,
            csrf_token=cached.csrf_token,
            session_id=cached.session_id
        )
        
        print("Initialised client. Listing notebooks...")
        notebooks = client.list_notebooks(debug=True)
        print(f"Found {len(notebooks)} notebooks")
        for nb in notebooks[:5]:
            print(f"- {nb.title} ({nb.id})")
            
    except Exception as e:
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
