import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_path, file_path))
    valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path

    if not os.path.isfile(target_dir):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    
    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'
    

    try:
        command = ["python", target_dir]

        if args != None:
            command.extend(args)

        output = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30, check=True)

        error_output = ""

        
        if output.returncode != 0:
            error_output += f'Error: Process exited with code {output.returncode}\n'
        elif output.stdout != None and output.stderr != None:
            error_output += f'\nSTDOUT:\n{output.stdout}\nSTDERR:\n{output.stderr}\n'
            return error_output
        else:
            error_output += 'No output produced\n'
            return error_output
        
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path from the current directory to the python file that should be ran (example: file.txt or directory/file.txt).",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="The arguments to be passed to the python file (Defaults to None if no arguments are given).",
                items=types.Schema(
                    type=types.Type.STRING,
                ),
            ),
        },
    ),
)

    