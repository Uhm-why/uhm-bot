import os
from google.genai import types

def write_file(working_directory, file_path, content):
    if os.path.isdir(os.path.join(working_directory, file_path)):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_path, file_path))
    valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path
    
    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    directory = os.path.dirname(target_dir)
    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(target_dir, "w") as file:
        file.write(content)
        
    return f'Successfully wrote to "{file_path} ({len(content)} characters written)"'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path from the current directory to the file that should be written (example: file.txt or directory/file.txt).",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to be written to the specified file.",
            ),
        },
    ),
)