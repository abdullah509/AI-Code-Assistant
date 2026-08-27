from smolagents import tool, DuckDuckGoSearchTool


@tool
def search_documentation(query: str) -> str:
    """ Searches the internet for programming documentation, 
    Stack Overflow answers and technical articles. 

    Args:
        query (str): The programming issue 
    """

    web_search_tool = DuckDuckGoSearchTool(max_results=1)
    results = web_search_tool(query)
    return results

@tool
def read_file(file_path: str) -> str:
    """ Read file and explain it to the user 

    Args:
        file_path (str): The path to the file to be uploaded.
    """
    with open(file_path, 'r') as file:
        return file.read()
    