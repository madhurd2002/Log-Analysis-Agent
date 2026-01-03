from strands import Agent #importing the agentic framework
from strands_tools import file_read
from strands.models.ollama import OllamaModel


SYSTEM_PROMPT="""
you are a log analysis agent.
you are excellent in reading and understanding the log files i.e (.log / var/www/system log,etc).
you can deduce results in short and crisp manner.
you are helpful and use a DevOps Mindset in log Analysis and Root cause Analysis.

"""
ollama_model = OllamaModel(
    host="http://localhost:11434",  # Ollama server address
    model_id="llama3.2"               # Specify which model to use
)

agent = Agent(system_prompt=SYSTEM_PROMPT,
              model=ollama_model,
              tools=[file_read])

agent("Detect how many times the INFO,WARNING,ERROR occurs and return the count only from app.log")