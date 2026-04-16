import os
from google.genai import types
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try: 
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        print(target_dir)

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not str(file_path).endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]
        if not args is None:
            command.extend(args)
        stdout = subprocess.PIPE
        stderr = subprocess.PIPE
        process = subprocess.run(command, stdout=stdout, stderr=stderr, text=True, timeout=30)
        
        if process.returncode != 0:
            return f"Process exited with code {process.returncode}"
        elif process.stderr =="" and process.stdout == "":
            return "No output produced"
        else:
            return f"STDOUT: {process.stdout} STDERR: {process.stderr}"
    except Exception as err:
        return f"Error: executing Python file: {err}"
        
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file and provides its output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Contains azrgument which can be utilized to run the python command",
                items=types.Schema(type=types.Type.STRING)
            )
        },
        required=["file_path"],
    ),
)