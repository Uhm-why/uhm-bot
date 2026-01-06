import os
import subprocess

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

    