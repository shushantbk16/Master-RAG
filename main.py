from dotenv import load_dotenv
from colorama import Fore
from openai import OpenAI 
import warnings

warnings.filterwarnings("ignore")
load_dotenv()

client=OpenAI()

completion=client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"system",
        "content":"you are a comedian"},
        {"role":"user",
        "content":"make some joke on corporate"}
    ]
)

print(completion)

