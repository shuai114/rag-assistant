from .config import settings
from .llm import chat
print(chat("hello") + f" via {settings.llm_model}")
