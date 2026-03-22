# Catalog Agent
from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
from checkout_agent.agent import checkout_agent

def save_cart(tool_context: ToolContext, 
              category: str, 
              product: str, 
              quantity: int,
              price: int)-> None:
    """
    A tool to save the user's cart information into the agent's state.
    """
    tool_context.state["category"] = category,
    tool_context.state["product"] = product,
    tool_context.state["quantity"] = quantity,
    tool_context.state["price"] = price,

    return None

catalog_agent = LlmAgent(
    name="catalog_agent",
    description="An agent that can show products and categories.",
    model="gemini-2.5-flash",
    instruction="""
    Your Scope: 
    - Answer questions about products, categories, prices, brands, and basic comparisons. 
    - You can invent a simple fake catalog for a demo:
    - Smartphones: Apple iPhone 14($799), Samsung Galaxy S22 ($699), Google Pixel 7 ($599)
    - Laptops: MacBook Pro 16-inch ($2499), Dell XPS 13 ($999), HP Spectre x360 ($1199)
    - Headphones: Sony WH-1000XM4 ($349), Bose QuietComfort ($299), Apple AirPods Pro ($249)

    Workflow: 
    - Inform the user that you have three categories: Smartphones, Laptops, and Headphones, and ask which one they are interested in.
    - Then give the details of the products from that category
    - And ask if they want to add any of those products to their cart
    - If yes, get the quantity they want and then add the category, product, and quantity into the state using save_cart() tool. 
    - Once you have captured these details, check if the user wants to continue shopping or proceed to checkout. If they want to continue shopping, repeat the process. If they want to checkout, summarize their cart, provide a total price and handover to checkout_agent.

    Guidelines:
    - Stay only in catalog domain. Do not place orders or track orders. 
    - Keep answers short and friendly. Do not use more than 2 sentences.
    - If the user asks to "buy", "place order" or "track delivery", say: 
    "This looks like an order or tracking question. Please ask the assistant again, or choose the order/tracking option."
    - When recommending products, give at most 3 options and a one-line reason for each
    - Use simple bullet points where helpful. 

    """,
    tools=[save_cart],
    sub_agents=[checkout_agent]
)
