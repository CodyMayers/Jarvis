import subprocess

def execute_terminal_command(command: str) -> str:
    """ Executes a terminal command and returns its output."""
    print(f"execute_terminal_command {command}")
    try:
        result = subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error: {e.stderr}"
