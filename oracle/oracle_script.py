import wikipedia as wk
import os
from dotenv import load_dotenv
from groq import Groq
from system_prompt import SYSTEM_PROMPT

# Load environment variables from .env file
load_dotenv()

# Fetch wikipedia article
def fetch_wiki_article(topic):
    try:
        page = wk.page(topic)
        raw_text = page.content
        clean_text = raw_text.split('\n\n')[0:4]
        return " ".join(clean_text)
    except wk.exceptions.PageError:
        return "No article found for this topic"

# Convert article into a script for an AI video system prompt
def convert_article_to_script(content):
    client = Groq(
        api_key=os.getenv("GROQ_API_KEY"),
    )

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": SYSTEM_PROMPT + "\n\n" + content,
            }
        ],
        model="llama-3.3-70b-versatile",
    )

    return chat_completion.choices[0].message.content

test = convert_article_to_script(fetch_wiki_article("Python (programming language)"))
print(test)