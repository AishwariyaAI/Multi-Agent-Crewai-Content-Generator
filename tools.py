from crewai_tools import TavilySearchTool
from dotenv import load_dotenv

load_dotenv()

search_tool = TavilySearchTool(
    max_results=5
)