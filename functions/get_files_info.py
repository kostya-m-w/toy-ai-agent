import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        if not os.path.isdir(working_directory):
            return f'Error: "{working_directory}" is not a directory'

        abs_work_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_work_path, directory))

        target_dir_valid = os.path.commonpath([abs_work_path, target_dir]) == abs_work_path
        
        if not target_dir_valid:
            return f'Error: Cannot list "{target_dir}" as it is outside the permitted working directory'
        
        dir_name = directory
        if dir_name == '.':
            dir_name = 'current'
        else:
            dir_name = f"'{dir_name}'"
        result = f"Result for {dir_name} directory:\n" 
        for entry in os.listdir(target_dir):
            file_path = os.path.join(target_dir, entry)
            size = os.path.getsize(file_path)
            is_dir = os.path.isdir(file_path)
            file_info = f"  - {entry}: file_size={size} bytes, is_dir={is_dir}\n" 
            #print(file_info)
            result += file_info

        return result
    except Exception as exc:
        return f'Error: {exc}'

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
