import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if len(sys.argv) < 2:
    print(f"error...provied prompt!! main.py \"prompt\" !! optional :: --verbose")
    sys.exit(1)

verbose = False
args = sys.argv[1:]

if "--verbose" in args:
    verbose = True
    args.remove("--verbose")

prompt = " ".join(args)

client = genai.Client(api_key=api_key)

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. 
You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. 
If you have all the information you need, provide a final reposne to the user explaning what changes were made and why.
"""

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

#start message
messages = [
    types.Content(role="user", parts=[types.Part(text=prompt)]),
]

#main feedback loops..20 times!
for i in range(20):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,  #always pass full history
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            ),
        )

        #1)add each candidates content to the conversation(plans/function calls)
        if response.candidates:
            for cand in response.candidates:
                if cand.content:
                    messages.append(cand.content)

        #2)if function calls, execute and append results to messages
        if response.function_calls:
            for fc in response.function_calls:
                function_call_result = call_function(fc, verbose=verbose)

                #must have a function_response back
                if (
                    not function_call_result.parts
                    or not function_call_result.parts[0].function_response
                    or function_call_result.parts[0].function_response.response is None
                ):
                    raise RuntimeError("Fatal: No function response returned")

                #append tool result -> inner_feedback_loop
                messages.append(
                    types.Content(
                        role="user",
                        parts=function_call_result.parts,
                    )
                )

            continue

        #3)if no function calls and we have text, task done!!
        if response.text:
            print("Final response:")
            print(response.text)
            break

        #4)if nothing useful returned — stop
        print("No function calls or text returned, stopping.")
        break

    except Exception as e:
        print(f"Error in loop: {e}")
        break
else:
    print("Max iterations reached without final response.")

if verbose:
    print(f'User prompt: "{prompt}"')
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
