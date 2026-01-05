import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    if not os.path.isfile(os.path.join(working_directory, file_path)):
        return f'Error: File not found or is not regular file: "{file_path}"'
    
    absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_path, file_path))
    valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path
    
    if not valid_target_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    with open(target_dir, "r") as file:
        file_content_string = file.read(MAX_CHARS)

        if file.read(1):
            file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    return file_content_string