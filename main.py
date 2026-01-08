import os
import argparse
from functions.call_function import available_functions, call_function
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError("API key not found")

client = genai.Client(api_key=api_key)

def main():
    parser = argparse.ArgumentParser(description="Uhm-bot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    function_results = []

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0))

        if response.candidates != None:
            for content in response.candidates:
                messages.append(content)

        if response.usage_metadata == None:
            raise RuntimeError("Usage metadata is empty")
    
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        if response.function_calls != None:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call)

                if not function_call_result.parts:
                    raise Exception("function_call_result has empty parts list")
            
                if not function_call_result.parts[0].function_response:
                    raise Exception("first item of function_call_response's function_call.parts is empty")

                if not function_call_result.parts[0].function_response.response:
                    raise Exception("function_call_result.parts[0].function_response.response is empty")
            
                function_results.append(function_call_result.parts[0])

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                
                messages.append(types.Content(role="user", parts=function_results))
        else:
            print(f"Response:\n{response.text}")
            break
    else:
        print("Error: Model did not return a final response after 20 iterations")
        exit(1)
    

if __name__ == "__main__":
    main()
