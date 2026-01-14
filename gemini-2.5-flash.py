from google import genai
from google.genai.types import HttpOptions
from google.genai.types import GenerateContentConfig, ThinkingConfig

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="How AI works?",
    config=GenerateContentConfig(
        thinking_config=ThinkingConfig(
            thinking_budget=0,  # Use `0` to turn off thinking
        )
    ),
)
print(response.text)
print("=============")
print(response.usage_metadata)
