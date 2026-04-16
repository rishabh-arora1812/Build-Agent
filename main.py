import os
from dotenv import load_dotenv
from google import genai
import argparse
import sys
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
from get_response import get_response_from_agent

def main():
    print("Hello from build-agent!")
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("didn't get the proper gemini key")

    get_response_from_agent(api_key)
    
    sys.exit(1)

if __name__ == "__main__":
    main()
