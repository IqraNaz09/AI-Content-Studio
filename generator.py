
import os
import json
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Get Groq API Key
api_key = os.getenv("GROQ_API_KEY")

# Initialize Groq Client
if not api_key:
    raise ValueError("GROQ_API_KEY not found. Please check your .env file.")

client = Groq(api_key=api_key)


def generate_content(prompt):

    try:
        # Send request to Groq AI
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional AI content writer. Always return valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            response_format={"type": "json_object"},
            max_completion_tokens=3000
        )

        # Extract AI response
        result = response.choices[0].message.content

        # Convert JSON response into Python dictionary
        generated_content = json.loads(result)

        return generated_content

    except json.JSONDecodeError:
        raise ValueError("AI returned an invalid JSON response.")

    except Exception as e:
        raise Exception(f"Content generation failed: {str(e)}")
