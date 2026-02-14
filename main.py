from dotenv import load_dotenv
from colorama import Fore
from groq import Groq 
import warnings

warnings.filterwarnings("ignore")
load_dotenv()

client=Groq()

# llama3-8b-8192 has been decommissioned. Use a supported model such as
# "gpt-4o-mini" or another currently available Groq chat model.
completion=client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": "you are a comedian"},
        {"role": "user", "content": "make some joke on corporate"}
    ]
)

print(completion.choices[0].message.content)

