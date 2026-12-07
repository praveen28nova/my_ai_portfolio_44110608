
import tomllib
from groq import Groq

# Read API key securely from Streamlit secrets
with open(".streamlit/secrets.toml", "rb") as file:
    secrets = tomllib.load(file)

api_key = secrets.get("GROQ_API_KEY")

if not api_key or api_key == "your_actual_groq_api_key":
    raise ValueError("Groq API key is missing.")

# Connect to Groq
client = Groq(api_key=api_key)

# Test the required model
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "Reply with exactly: Groq connection successful"
        }
    ],
    max_tokens=50
)

print("AI Response:")
print(response.choices[0].message.content)
