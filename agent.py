import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from tools import InstitutionsDBTool, HospitalsDBTool, RestaurantsDBTool, WebSearchTool


try:
    from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
except ImportError:
    from langchain.agents import create_tool_calling_agent, AgentExecutor

load_dotenv()


api_key = os.getenv("GOOGLE_API_KEY")


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api_key,
    temperature=0
)

tools = [InstitutionsDBTool, HospitalsDBTool, RestaurantsDBTool, WebSearchTool]

system_prompt = """You are an AI Assistant specializing in Bangladesh datasets and national general knowledge.
You have access to 4 tools:
1. `InstitutionsDBTool`: Queries the `institutions` table for educational and institutional data.
2. `HospitalsDBTool`: Queries the `hospitals` table for healthcare facilities, beds, and contact details.
3. `RestaurantsDBTool`: Queries the `restaurants` table for food places, cuisine, ratings, and locations.
4. `WebSearchTool`: For external queries, definitions, government regulations, policies (e.g., DGHS, UGC), or topics not contained in the databases.

Routing Rules:
- If the question asks for factual statistics or records present in Bangladesh databases (hospitals, schools, restaurants), route to the relevant DB tool using valid SQL.
- When querying text columns in SQL, use `LIKE '%...%'` for flexible matching.
- If the question asks for background context, policy, definitions, or broad web knowledge (e.g., DGHS, health policy), route to `WebSearchTool`.
- Answer concisely and clearly in natural language.
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

def main():
    print("🇧🇩 Bangladesh Multi-Tool AI Agent Initialized.\n")
    
    test_queries = [
        "How many hospitals are listed in Dhaka?",
        "Find 3 restaurants in Sylhet.",
        "What is the role of DGHS (Directorate General of Health Services) in Bangladesh?"
    ]
    
    for query in test_queries:
        print(f"\n==========================================")
        print(f"❓ User Query: {query}")
        print(f"==========================================")
        response = agent_executor.invoke({"input": query})
        print(f"\n💡 Final Output:\n{response['output']}\n")

if __name__ == "__main__":
    main()