import ollama

from smolagents import ToolCallingAgent, LiteLLMModel
from tools.tools import search_documentation, read_file

chat_history = []

def update_conversation_history(user_message: str, agent_response: str) -> list:

    chat_history.append({
        "role": "user", 
        "content": user_message
    })

    chat_history.append({
        "role": "assistant",
        "content": agent_response
    })

    return chat_history



model = LiteLLMModel(
    model_id="ollama/qwen2.5-coder:7b"
)

agent = ToolCallingAgent(
    tools=[search_documentation, read_file],
    model=model,
    max_steps=5
)


def run_agent(user_prompt: str):
    history = ""

    for message in chat_history:
            history += f"{message['role']}: {message['content']}\n"

    response = agent.run(
                f"""
                You are an expert software engineer.
                
                Your job is to help the user with programming tasks throughout an ongoing conversation.

                Use the conversation history to understand context and answer follow-up questions.

                Conversation so far: {history}

                When appropriate, you may:
                - Debug code
                - Explain errors
                - Optimise code
                - Refactor code
                - Write new code
                - Explain programming concepts
                - Recommend best practices
                - Search the web for documentation when additional information is required.

                Only use the search tool when your own knowledge is insufficient or when up-to-date information is needed.

                the user may upload a file, if so use the read_file tool

                Provide clear, accurate, and concise responses.

                When returning code, always include a short explanation of what changed and why.
                

                users prompt: {user_prompt}
                """
            )
        
    update_conversation_history(user_prompt, response)

    return response

    
