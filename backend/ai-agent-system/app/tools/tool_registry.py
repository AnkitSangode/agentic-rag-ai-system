from app.tools.rag_tool import RAGTool
from app.tools.search_tool import SearchTool


def get_tool_descriptions():
    desc = ""

    for tool in TOOLS.values():
        desc += f"{tool.name}: {tool.description}\n"

    return desc


TOOLS = {
    "rag": RAGTool(),
    "search": SearchTool(),
}