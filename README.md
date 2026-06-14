# Multi-Agent Research System

A sophisticated multi-agent orchestration setup that divides a research topic request into distinct parts: researching, summarizing, and coordinating. This workflow showcases cooperative execution among agents.

## Architecture

This project is built using three cooperating agents:
1. **ResearchAgent**: Uses the `google_search` tool to find 2-3 relevant articles/facts on the topic and presents them with citations.
2. **SummarizerAgent**: Consumes the research findings and generates a clean, concise bulleted list of 3-5 key points.
3. **ResearchCoordinator (Root Agent)**: Manages the sequence of tasks. It invokes the `ResearchAgent` first, takes its findings, invokes the `SummarizerAgent`, and then outputs the final result to the user.

---

## Features

- **Cooperating Agents**: Multi-agent interaction model leveraging `AgentTool`.
- **Gemini-Powered Engine**: Uses `gemini-2.5-flash-lite` for cost-efficient, fast task orchestration.
- **Robust Error Handling**: Employs `HttpRetryOptions` to handle API rate limiting and server issues.
- **Interactive Session Loop**: Keeps querying the user for input and stops execution when `exit` is entered.

---

## Getting Started

### Prerequisites

Ensure you have Python 3 and the required libraries installed:
```bash
pip install google-genai google-adk
```

### Environment Variables

You must configure the `GEMINI_API_KEY` environment variable:

- **Windows (CMD)**:
  ```cmd
  set GEMINI_API_KEY="your-api-key"
  ```
- **Windows (PowerShell)**:
  ```powershell
  $env:GEMINI_API_KEY="your-api-key"
  ```
- **Linux/macOS**:
  ```bash
  export GEMINI_API_KEY="your-api-key"
  ```

---

## How to Run

You can run this project in two different environments:

### 1. Standalone Python Script (Recommended for Terminal)
Execute the script using python:
```bash
python "Multi Agent.py"
```
Once started, type your research queries at the prompt. Enter `exit` to quit the session.

### 2. Jupyter Notebook
Open the notebook:
```bash
jupyter notebook "Multi Agent.ipynb"
```
Run all the cells sequentially. The final code cell launches the interactive loop.
