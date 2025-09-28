import uuid
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.prebuilt import create_react_agent
from tools.terminal_commands import windows_command
from tools.file_operations import read_code, write_code
from tools.apply_patch import apply_patch
from tools.directory_commands import list_directory
import os
from dotenv import load_dotenv

load_dotenv()  # take environment variables



class Jarvis:
    def __init__(self, conversation_id: str | None = None) -> None:
        self.config = {"configurable": {
            "thread_id": conversation_id or str(uuid.uuid4())}}
        SYSTEM_PROMPT = """
        You are J.A.R.V.I.S., a software development assistant.
        """
        self.agent = create_react_agent(
            model=ChatOpenAI(
                name="gpt-4.1-mini",
                temperature=0
            ), #ChatOllama(model="gpt-oss:20b"),
            tools=[windows_command, read_code, write_code, apply_patch, list_directory],
            prompt=SYSTEM_PROMPT,
            checkpointer=InMemorySaver(),
        )

    def query(self, prompt: str) -> str:
        messages = {
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
        response = self.agent.invoke(
            input=messages,
            config=self.config
        )
        return f"J.A.R.V.I.S. >>> {response['messages'][-1].content}"


if __name__ == "__main__":
    j = Jarvis()
    while True:
        user_input = input("You >>> ")
        if user_input.lower() in ["exit", "quit", "q"]:
            break
        print(j.query(user_input))
