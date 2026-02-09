import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        if not os.path.isdir(working_directory):
            return f'Error: "{working_directory}" is not a directory'

        abs_work_path = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_work_path, file_path))

        abs_file_path_valid = os.path.commonpath([abs_work_path, abs_file_path]) == abs_work_path
        if not abs_file_path_valid :
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist'

        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]

        if not args is None:
            command.extend(args)

        cp = subprocess.run(command, cwd=working_directory, text=True, capture_output=True, timeout=30)
        
        output_string = ''
        if cp.returncode != 0:
            output_string += f'Process exited with code {cp.returncode}'
        if len(cp.stdout) != 0:
            output_string = f'STDOUT: {cp.stdout}'
        if len(cp.stderr) != 0:
            output_string += f'STDERR: {cp.stderr}'
        if len(cp.stdout) == 0 and len(cp.stderr) == 0:
            output_string += 'No output produced'

        return output_string


    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Writes content specified by content to file specified by file_path relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to execute, relative to the working directory",
            ),
            "arguments": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to for python file to be executed with",
                items=types.Schema(type=types.Type.STRING)
            ),
        },
    ),
)
