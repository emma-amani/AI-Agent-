import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not full_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_path):
        return f'Error: File "{file_path}" not found.'

    if not full_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        completed_process = subprocess.run(
            ['python3', full_path] + args,
            cwd=working_directory,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=30,
            text=True
        )

        output = ""

        if completed_process.stdout:
            output += f"STDOUT:\n{completed_process.stdout}"
        if completed_process.stderr:
            output += f"\nSTDERR:\n{completed_process.stderr}"
        if completed_process.returncode != 0:
            output += f"\nProcess exited with code {completed_process.returncode}"
        if not output.strip():
            return "No output produced."

        return output.strip()

    except Exception as e:
        return f"Error: executing Python file: {e}"

