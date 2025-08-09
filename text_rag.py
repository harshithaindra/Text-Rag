from openai import OpenAI
from dotenv import load_dotenv
import os
import requests

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")  # Change if you want another env var name

model = "gemini-2.5-flash"
base_url = "https://generativelanguage.googleapis.com/v1beta/openai"

client = OpenAI(base_url=base_url, api_key=api_key)

url = "https://raw.githubusercontent.com/hereandnowai/vac/refs/heads/master/prospectus-context.txt"
response = requests.get(url)

script_dir = os.path.dirname(os.path.abspath(__file__))
file_name = os.path.join(script_dir, "profile-of-hereandnowai.txt")

with open(file_name, "wb") as f:
    f.write(response.content)

text_path = file_name
try:
    with open(text_path, "r", encoding="utf-8") as f:
        text_lines = f.readlines()
        text_context = "\n".join(line.strip() for line in text_lines if line.strip())
except Exception as e:
    print(f"error reading file {e}")
    text_context = "error extracting files from the txt file"


def ragbot(message, history):
    system_prompt = f"""You are caramel AI, answer the question based on the following context:
                 \n\n{text_context} \n\n
                  """
    messages = [{"role": "system", "content": system_prompt}]
    if history:
        for item in history:
            if isinstance(item, (list, tuple)) and len(item) == 2:
                user, bot = item
                messages.append({"role": "user", "content": str(user)})
                messages.append({"role": "assistant", "content": str(bot)})
    messages.append({"role": "user", "content": str(message)})
    response = client.chat.completions.create(model=model, messages=messages)
    return response.choices[0].message.content