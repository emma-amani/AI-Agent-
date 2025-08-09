from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python import run_python_file
from functions.write_file_content import write_file
from google.genai import types
def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    function_args = dict(function_call_part.args)
   

    function_args["working_directory"] = "./calculator"

    if verbose:
        print(print(f"Calling function: {function_call_part.name}({function_call_part.args})"))

    print(f" - Calling function: {function_call_part.name}")

    function_map = {
         "get_files_info": get_files_info,
         "get_file_content": get_file_content,
         "run_python_file": run_python_file,
         "write_file": write_file,
    }

    if function_name not in function_map:
        return types.Content(
            role = "tool",
            parts =[
                types.Part.from_function_response(
                    name = function_name,
                    response = {"error": f"Unknown function: {function_name}"}
                )
            ],
        )
    try:
        function_result = function_map[function_name](**function_args)
    except Exception as e:
        function_result = f"Error calling {function_name}: {str(e)}"

    # Return Content with the function response wrapped properly
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result}
            )
        ],
    )
