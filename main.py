from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

def main():
#    print("Hello from boot-dev-ai-agent!")
    pass


if __name__ == "__main__":
    main()

import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    print("GEMINI_API_KEY env variable is not set")
    exit

from google import genai

client = genai.Client(api_key=api_key)
#print(response.text)
#print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
#print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

import argparse
from google.genai import types

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

config=types.GenerateContentConfig(
    tools=[available_functions],
    system_instruction=system_prompt
)
response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=messages,
    config=config
)
print(response.text)
fcs = response.function_calls
print(fcs)
if not fcs is None and len(fcs) > 0:
    for function_call in response.function_calls:
        print(f"Calling function: {function_call.name}({function_call.args})")
        function_call_result = call_function(function_call)
        if function_call_result.parts is None or len(function_call_result.parts) == 0:
            raise('function call result parts are empty')
        if function_call_result.parts[0].function_response is None:
            raise('function call response is empty')
        if function_call_result.parts[0].function_response.response is None:
            raise('function call response RESPONSE is empty')
        if args.verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")


                                      


if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
