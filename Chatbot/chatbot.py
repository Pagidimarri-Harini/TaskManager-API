from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_community.utilities import GoogleSerperAPIWrapper
# Agent = LLM + Tools + System prompt + prompt
search = GoogleSerperAPIWrapper()
tools = [search.run]
system_prompt = "You are a assistant and can search on google for user queries"


llm = ChatGroq(model="openai/gpt-oss-20b")

agent = create_agent(
    model = llm,
    tools = tools,
    system_prompt=system_prompt
)

# query = "Who is Pagidimarri Harini"

# response = agent.invoke(
#     {
#         "messages":[{"role":"user", "content":query}]
#     }
# )

# print(response["messages"][-1].content)