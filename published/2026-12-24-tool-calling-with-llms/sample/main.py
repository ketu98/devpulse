# Tool Calling with LLMs - Mini POC

```python
# Required SDK and dependencies:
# - langchain-core: for tool calling and LLM interface
# - langchain-community: for tool execution utilities
# - pydantic: for schema validation
# - requests: for HTTP tool execution (simulated)

from langchain_core.tools import BaseTool
from langchain_core.runnables import RunnableSerializable
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import PromptTemplate
from lang tqdm import tqdm
import requests
import json
import time
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WeatherTool(BaseTool):
    name = "weather_tool"
    description = "Get current weather for a location"
    
    def _run(self, location: str) -> str:
        # Simulate API call with delay
        time.sleep(0.5)
        if location.lower() in ["new york", "nyc"]:
            return f"Current weather in {location}: 22°C, sunny"
        else:
            return f"Weather data not available for {location}"

class ToolCallingDemo:
    def __init__(self):
        self.tool = WeatherTool()
        self.tool_chain = self._build_tool_chain()
    
    def _build_tool_chain(self) -> RunnableSerializable:
        prompt = PromptTemplate.from_messages([
            ("system", "You are a helpful assistant that can use tools."),
            ("human", "What is the weather in {location}?"),
        ])
        
        return prompt | self.tool
    
    def execute(self, location: str) -> str:
        try:
            result = self.tool_chain.invoke({"location": location})
            return result
        except Exception as e:
            logger.error(f"Tool execution failed: {e}")
            raise RuntimeError(f"Tool execution failed: {str(e)}")
    
    def test_tool_call(self):
        # Test valid location
        assert self.execute("New York") == "Current weather in New York: 22°C, sunny"
        
        # Test invalid location
        try:
            self.execute("Fictional City")
            assert False, "Expected error for invalid location"
        except RuntimeError as e:
            assert "Weather data not available" in str(e), "Error message should indicate data unavailability"
        
        # Test empty input
        try:
            self.execute("")
            assert False, "Expected error for empty input"
        except RuntimeError as e:
            assert "location" in str(e), "Error message should reference input parameter"

if __name__ == "__main__":
    demo = ToolCallingDemo()
    demo.test_tool_call()
    print("✅ Tool calling test passed successfully")
