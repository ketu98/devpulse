<!-- Generated draft: not yet verified. Review and run before publication. -->

## What this demonstrates

This POC demonstrates tool calling with large language models using LangChain. It defines a `WeatherTool` that simulates retrieving weather data for a location and integrates it into a prompt-driven chain for execution.

## How it works

The `WeatherTool` inherits from `BaseTool`, with a `_run` method that returns simulated weather data. A prompt template guides the LLM to invoke this tool. The `ToolCallingDemo` class builds a chain that combines the prompt with the tool and validates inputs via assertions.

## How to run

```bash
pip install langchain-core langchain-community pydantic requests tqdm
```

Run the script:
```bash
python tool_calling_demo.py
```

## Things to try

- Modify the `WeatherTool` to return different weather for other cities.
- Add error handling for network timeouts.
- Integrate a real weather API (e.g., OpenWeatherMap) with proper auth.
- Add input validation using Pydantic.

⚠️ **Review blocker**: `tqdm` is imported but not used. The dependency `tqdm` is listed without version. Version specification is missing. This is a critical gap.
