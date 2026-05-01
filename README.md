# OpenRouter API Tester

A simple Python CLI tool to test OpenRouter API chat completions.

## Setup

1.  **Dependencies**: Install the required packages.
    ```bash
    pip install httpx python-dotenv click
    ```
    (Or use `uv sync` if you have `uv` installed)

2.  **Configuration**: Create a `.env` file in the root directory and add your OpenRouter API key.
    ```text
    OPENROUTER_API_KEY=your_api_key_here
    ```

## Usage

Run the tool by passing a prompt as an argument:

```bash
python src/cli/main.py "What is the capital of France?"
```

### Options

*   `--model`: Specify the OpenRouter model to use (default: `openai/gpt-3.5-turbo`).
    ```bash
    python src/cli/main.py "Tell me a joke" --model anthropic/claude-2
    ```

## Testing

Run tests using `pytest`:

```bash
PYTHONPATH=. pytest
```
