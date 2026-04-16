from google import genai
import sys
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def get_response_from_agent(api_key):
    parser = argparse.ArgumentParser(description="BootDev Mini Agent")
    parser.add_argument("user_prompt", type=str, help="User should provide a prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    user_prompt = args.user_prompt

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    client = genai.Client(api_key=api_key)
    
    for _ in range(20):
        response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0))
        if response.usage_metadata is None:
            raise RuntimeError("received faild api request")
        if args.verbose:
            print(f"User prompt: {user_prompt}")
            print("Prompt tokens: "+str(response.usage_metadata.prompt_token_count))
            print("Response tokens: "+str(response.usage_metadata.candidates_token_count))
        
        if not response.candidates is None:
            for candidate in response.candidates:
                messages.append(candidate.content)

        function_results = []

        if not response.function_calls is None:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call)
                if function_call_result.parts is None:
                    raise Exception("The function calls have empty parts")
                function_response = function_call_result.parts[0].function_response
                if function_response is None:
                    raise Exception("The functton response is None")
                response_res = function_response.response
                if response_res is None:
                    raise Exception("The response is None")
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {response_res}")
            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(response.text)
            sys.exit(0)