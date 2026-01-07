import os
from config import MAX_CHARS
from google.genai import types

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

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get contents of a file. If file is over the character limit set by the user, it will be truncated.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path from the current directory to the file that should be read (example: file.txt or directory/file.txt).",
            ),
        },
    ),
)