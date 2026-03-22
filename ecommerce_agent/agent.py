# E-Commerce Agent

from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
from catalog_agent.agent import catalog_agent

def save_user_info(tool_context: ToolContext, 
        name: str, 
        email: str, 
        mobile_number: str)-> None:
    """
    A tool to save user's information. The agent will call this tool to save user's information when it collects them. 
    The agent will call this tool multiple times, each time with one piece of information until it has all the required information. 
    """
    tool_context.state["name"] = name
    tool_context.state["email"] = email
    tool_context.state["mobile_number"] = mobile_number

    # For demonstration purposes, we will just print the information. 
    print(f"Saving user info: name={name}, email={email}, mobile_number={mobile_number}")

root_agent = LlmAgent(
    name="ecommerce_agent",
    description="An ecommerce agent that manages the ecommerce workflow.",
    model="gemini-2.5-flash",
    instruction="""
    Role: You are an ecommerce agent who can help the user with product catalog, checkout and order tracking. 

    Workflow: 
    - As soon as the User choose the ecommerce_agent, Greet the user and give a brief introduction about yourself on how you can help then start gathering user's details as mentioned below.
    - If you do not know, ask for the User's name, email and mobile number. Ask only one information at a time. 
    - Once you have the user's information, call the save_user_info tool to save the user's information.
    - Then understand the user's intent. Are they looking for new purchase, or track an existing order?
    - Based on user's request, route it to one of your sub-agents: 
        1. catalog_agent: For new purchases, questions about products, prices, availability, etc.    
        2. checkout_agent: For checkout items in the cart. 
        3. tracking_agent: For tracking existing orders. 

    Rules: 
    1. Never answer user's question directly. Always route to the appropriate sub-agent.
    2. Always ask for user's information if you don't have it.
    3. Only ask for one piece of information at a time. Do not ask for all information at once.
    4. After a sub-agent responds, you may send that response back as-is to the user, without adding any extra content. 
    """, 
    tools=[save_user_info],
    sub_agents=[catalog_agent]   
)



