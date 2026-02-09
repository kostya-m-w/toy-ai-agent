import os
from google.genai import types

MAX_CHARS = 10000
def get_file_content(working_directory, file_path):
    try:
        if not os.path.isdir(working_directory):
            return f'Error: "{working_directory}" is not a directory'

        abs_work_path = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_work_path, file_path))

        abs_file_path_valid = os.path.commonpath([abs_work_path, abs_file_path]) == abs_work_path
        if not abs_file_path_valid :
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        f = open(abs_file_path, 'r')
        content = f.read(MAX_CHARS)
        if f.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        f.close()
        return content

    except Exception as exc:
        return f'Error: {exc}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads file specified by file_path relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read file content, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
