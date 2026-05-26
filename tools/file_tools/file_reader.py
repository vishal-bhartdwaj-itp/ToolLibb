from google.adk.tools import FunctionTool


def read_file(path: str) -> str:
    """Read text from a file."""

    with open(path, "r", encoding="utf-8") as file:
        return file.read()


file_reader_tool = FunctionTool(func=read_file)