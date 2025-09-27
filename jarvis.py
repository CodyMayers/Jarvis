from langgraph.prebuilt import create_react_agent
from langchain_ollama import ChatOllama
from langgraph.checkpoint.memory import InMemorySaver
import uuid
from tools.terminal_commands import execute_terminal_command

    
class Jarvis:
    def __init__(self, conversation_id: str | None=None) -> None:
        self.config = {"configurable": {"thread_id": conversation_id or str(uuid.uuid4())}}
        self.agent = create_react_agent(
            model=ChatOllama(model="gpt-oss:20b"),
            checkpointer=InMemorySaver(),
            tools=[execute_terminal_command]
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
