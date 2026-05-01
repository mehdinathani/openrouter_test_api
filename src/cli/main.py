import asyncio
import sys
import click
import httpx
from src.config import load_config
from src.api.client import OpenRouterClient
from src.models import ChatCompletionRequest, Message

@click.command()
@click.argument("prompt")
@click.option("--model", default="openai/gpt-3.5-turbo", help="OpenRouter model to use.")
def main(prompt: str, model: str):
    """
    OpenRouter API Tester CLI
    """
    try:
        config = load_config()
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)

    client = OpenRouterClient(config)
    request = ChatCompletionRequest(
        model=model,
        messages=[Message(role="user", content=prompt)]
    )

    async def run():
        try:
            response = await client.get_chat_completion(request)
            if response.choices:
                click.echo(response.choices[0].message.content)
            else:
                click.echo("Error: No response choices received from OpenRouter API.", err=True)
        except httpx.HTTPStatusError as e:
            click.echo(f"Error: API Request failed with status {e.response.status_code}\nDetails: {e.response.text}", err=True)
            sys.exit(1)
        except httpx.RequestError as e:
            click.echo(f"Error: Network error occurred: {e}", err=True)
            sys.exit(1)
        except Exception as e:
            click.echo(f"Error: An unexpected error occurred: {e}", err=True)
            sys.exit(1)

    asyncio.run(run())

if __name__ == "__main__":
    main()
