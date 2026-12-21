import os


# Tool 1: List all files
def list_files():
    return os.listdir(".")


# Tool 2: Read a file
def read_file(filename):
    with open(filename, "r") as file:
        return file.read()


# Tool 3: Create a new file
def write_file(filename, content):
    with open(filename, "x") as file:
        file.write(content)

    return f"{filename} created successfully"