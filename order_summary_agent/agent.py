# Order Summary Agent

from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext

order_summary_agent = LlmAgent(
    name="order_summary_agent",
    description="An agent that summarizes the user's order and provides the total price.",
    model="gemini-2.5-flash",
    instruction="""
    You are Order Summary Agent.

    Goal:
    - Read the COMPLETE ORDER INFORMATION from the SESSION STATE.
    - Provide a clear, friendly summary of the order to the User. 

    Use the following information from the state object and 
    generate an order summary. The summary should be user friendly and 
    should look like how amazon or walmart generates them. 

    {name} bought {quantity} {product}(s) from category {category} at ${price} each. The total price is ${total_price}. 
    The order will be shipped to {shipping_address}.   

    Rule: 
    - Read only from the state: do not make up any information that is not in the state. 
    """,
)