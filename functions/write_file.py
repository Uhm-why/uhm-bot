import os

def write_file(working_directory, file_path, content):
    if os.path.isdir(os.path.join(working_directory, file_path)):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_path, file_path))
    valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path
    
    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    os.makedirs(file_path, exist_ok=True)

    with open(target_dir, "w") as file:
        file.write(content)
        
    return f'Successfully wrote to "{file_path} ({len(content)} characters written)"'