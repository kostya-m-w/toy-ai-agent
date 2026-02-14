from prompts import system_prompt
from google import genai
import os
import argparse
from google.genai import types
from dotenv import load_dotenv
from call_function import available_functions
from call_function import call_function

def roll(args, client, config):
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for i in range(20):
        print(f'iteration {i}')
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=config
        )
        fcs = response.function_calls
        print(f"Function calls: {fcs}")
        if not response.candidates is None:
            for cand in response.candidates:
                messages.append(cand.content)
        function_responses = []
        if fcs is None or len(fcs) == 0:
            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            print(response.text)
            exit(0)
        else:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)
                if function_call_result.parts is None or len(function_call_result.parts) == 0:
                    raise('function call result parts are empty')
                if function_call_result.parts[0].function_response is None:
                    raise('function call response is empty')
                if function_call_result.parts[0].function_response.response is None:
                    raise('function call response RESPONSE is empty')
                actual_result_data = function_call_result.parts[0].function_response.response
                if args.verbose:
                    print(f'Function Result: {actual_result_data}')
                if not isinstance(actual_result_data, dict):
                    actual_result_data = {"output": actual_result_data}
                messages.append(
                    types.Content(
                        role="tool", # Use "tool" or "function" depending on your specific SDK version
                        parts=[
                            types.Part.from_function_response(
                                name=function_call.name,
                                response=actual_result_data
                            )
                        ]
                    )
                )
                print(actual_result_data)

    print(f"Loop limit({20}) count reached")
    exit(1)



def main():
#    print("Hello from boot-dev-ai-agent!")
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        print("GEMINI_API_KEY env variable is not set")
        exit
    client = genai.Client(api_key=api_key)

    config=types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt
    )
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    roll(args, client, config)



if __name__ == "__main__":
    main()




#print(response.text)
#print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
#print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


