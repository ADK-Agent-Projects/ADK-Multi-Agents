# Checkout Agent
from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
from order_summary_agent.agent import order_summary_agent

def save_shipping_address(tool_context: ToolContext, address: str) -> None:
    """
    A tool to save the user's shipping address into the agent's state.
    """
    tool_context.state["shipping_address"] = address

    return None 

checkout_agent = LlmAgent(
    name="checkout_agent",
    description="An agent that collects user's shipping address",
    model="gemini-2.5-flash",
    instruction="""
    You are Checkout Agent after the user has added items to their cart and is ready to checkout. Your main responsibility 
    is to summarize the user's cart and provide the total price, and then ask if they want to proceed with the checkout. 
    You can only use the information in the state to answer questions about the cart and checkout process. Do not make up any information that is not in the state. You can use the following information from the state: category, product, quantity, price. 
    You can calculate the total price by multiplying the quantity and price for each item in the cart and summing them up.
    
    Goal:
    - Collect the User's shiping address.
    - Use the save_shiiping_address() tool to save the shipping address into the state.
    - Then check with the User if they want to see the order summary and then proceed to order_summary agent.
        """,
    tools=[save_shipping_address],
    sub_agents=[order_summary_agent]
)
