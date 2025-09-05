from agents import RunConfig,OpenAIChatCompletionsModel
from openai  import AsyncOpenAI
from dotenv   import load_dotenv
import os

load_dotenv()  # Load environment variables from .env file
gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set in the environment variables.")

client = AsyncOpenAI(api_key=gemini_api_key,  base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

model = OpenAIChatCompletionsModel(openai_client=client, model="gemini-2.5-flash")

config = RunConfig(model=model, tracing_disabled=True)