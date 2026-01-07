import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    if not os.path.isdir(os.path.join(working_directory, directory)):
        return f'Error: "{directory}" is not a directory'
    
    absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_path, directory))
    valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path
    
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    dir_list = os.listdir(target_dir)

    output = ""

    if directory == ".":
        output = output + "Result for current directory:\n"
    else:
        output = output + f"Result for '{directory}' directory:\n"

    for file in dir_list:
        output = output + f"  - {file}: file_size={os.path.getsize(os.path.join(target_dir, file))} is_dir={os.path.isdir(os.path.join(target_dir, file))}\n"
    return output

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