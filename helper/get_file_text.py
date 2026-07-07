def get_file_text(file_path) -> str:
    """
    Reads the content of a file and returns it as a string.

    Args:
        file_path (str): The path to the file.
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()
    