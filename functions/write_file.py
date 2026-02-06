import os

def write_file(working_directory, file_path, content):
    try:
        if not os.path.isdir(working_directory):
            return f'Error: "{working_directory}" is not a directory'

        abs_work_path = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_work_path, file_path))

        abs_file_path_valid = os.path.commonpath([abs_work_path, abs_file_path]) == abs_work_path
        if not abs_file_path_valid :
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
        
        abs_dir_name = os.path.dirname(abs_file_path)
        os.makedirs(abs_dir_name, exist_ok=True)

        if os.path.isdir(abs_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        with open(abs_file_path, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as exc:
        return f'Error: {exc}'

