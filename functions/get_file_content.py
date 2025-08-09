import os
from functions.config import MAX_FILE_CHARACTERS  # This comes from config.py

def get_file_content(working_directory, file_path):
    try:
        # Resolve full path
        full_path = os.path.abspath(os.path.join(working_directory, file_path))
        working_directory = os.path.abspath(working_directory)

        # Safety check: don't allow escaping the working directory
        if not full_path.startswith(working_directory):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check if it’s a real file (not a directory, not a symlink, not missing)
        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read the file
        with open(full_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Truncate if too long
        if len(content) > MAX_FILE_CHARACTERS:
            truncated = content[:MAX_FILE_CHARACTERS]
            return truncated + f'\n[...File "{file_path}" truncated at {MAX_FILE_CHARACTERS} characters]'

        return content

    except Exception as e:
        return f"Error: {str(e)}"

