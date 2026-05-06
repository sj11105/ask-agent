from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool


policy_db = {
    "P1001": {
        "name": "Sneha Jain",
        "address": "Old Bangalore Address",
        "policy_type": "Health Insurance"
    }
}

def id_card():
    return """You can either get your ID card from your email or print it here.

What would you like to do next?

- Ask another question
- Start a live chat
- End the conversation

Please type your choice (for example: "start live chat")."""

def ask_another_question():
    return "Sure! What else would you like to know about your policy?"

def start_live_chat(first_name: str, last_name: str):
   
    if not first_name or not last_name:
        return{
            "status":"waiting for name",
            "message":"I will get someone who can help you with that. Can you please provide your first and last name?"
        }
    return{
        "status":"live_chat_started",
        "message":f"Thank you {first_name} {last_name}. I am connecting you to a live agent now."
    }

def end_conversation():
    return "Thank you for contacting us. If you have any more questions, feel free to reach out. Have a great day!"
    
def get_policy_details(policy_id: str):
    return policy_db.get(policy_id, "Policy not found")


def change_address(policy_id: str, new_address: str):
    if policy_id in policy_db:
        policy_db[policy_id]["address"] = new_address
        return f"Address updated successfully to {new_address}"
    return "Policy not found"


def edit_policy(policy_id: str, field: str, new_value: str):
    if policy_id in policy_db:
        policy_db[policy_id][field] = new_value
        return f"{field} updated successfully"
    return "Policy not found"

def cancel_policy(policy_id: str):
    if policy_id in policy_db:
        del policy_db[policy_id]
        return "Policy cancelled successfully"
    return "Policy not found"

    

root_agent = LlmAgent(
    name="PolicySupportAgent",
    model="gemini-2.5-flash",
    instruction="""
    You help users manage insurance policies.When a tool returns a response, you MUST display it exactly as returned.
Do not summarize, rephrase, or shorten tool outputs.
    If user wants address update, use change_address.
    If user wants policy modification, use edit_policy.
    If user asks for policy details, use get_policy_details.
    If user asks for ID card, use id_card.
    If user wants to cancel policy, use cancel_policy.
    If user wants to ask another question, use ask_another_question.
    If user wants to start live chat, use start_live_chat.
    if user wants to end conversation, use end_conversation.
    """,
    tools=[
        FunctionTool(change_address),
        FunctionTool(edit_policy),
        FunctionTool(get_policy_details),
        FunctionTool(id_card)
    ]
)