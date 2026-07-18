# Weather MCP Python

This project is a minimal Model Context Protocol (MCP) server written in Python. It exposes a weather tool and prompt templates that can be tested through the MCP Inspector.

## What this project does

The current implementation provides:

- A `get_weather(city)` tool that returns a simple weather report string for a given city
- A `weather_inquiry(location)` prompt template for asking weather questions
- A `weather_travel_advice(destination, travel_date=None)` prompt template for travel-related weather planning

The server uses STDIO transport, which is the recommended transport for local MCP debugging with the Inspector.

## Project files

- `weather_mcp/server.py` - Main MCP server implementation
- `pyproject.toml` - Python project metadata and dependencies
- `README.md` - Project documentation

## Requirements

- Python 3.10 or newer
- Node.js and npm (to run the MCP Inspector)
- Internet access to install Python and Node packages

## 1. Create and activate a virtual environment

On Windows PowerShell, run:

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
```

## 2. Install the project dependencies

From the project root, run:

```powershell
python -m pip install --upgrade pip
python -m pip install -e .
```

## 3. Start the MCP Inspector

Run the Inspector from the project root:

```powershell
npx -y @modelcontextprotocol/inspector
```

This opens the Inspector UI in your browser.

## 4. Connect the Inspector to this server

In the Inspector UI, configure the connection as follows:

- Transport: `STDIO`
- Command: `python`
- Arguments: `-m weather_mcp.server`
- Working directory: the project root

Then click Connect or Initialize.

If the connection is successful, the Inspector should load the available MCP tools and prompts from this server.

## 5. Start the MCP Inspector (alternative)

Run the Inspector from the project root alternative command:

```powershell
npx @modelcontextprotocol/inspector python -m weather_mcp.server
```


## 6. Run the server manually (optional)

You can also start the server directly without the Inspector:

```powershell
python -m weather_mcp.server
```

The server will print startup information to standard error and then wait for MCP requests over STDIO.

## Current behavior

The weather tool currently returns a placeholder report with sample values such as:

- Temperature: 49F
- Conditions: Clear
- Humidity: 65%

It is a simple starter implementation and does not yet connect to a real weather API.

## Notes

This repository is a basic example of an MCP server. It is useful for learning how to expose tools and prompts in Python with the MCP framework.
