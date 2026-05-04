# from google.adk.agents.llm_agent import Agent
# from google.adk.tools import google_search

# root_agent = Agent(
#     model='gemini-2.5-flash',
#     name='root_agent',
#     description='A helpful assistant for user questions.',
#     instruction='Você é um assistente útil para perguntas dos usuários. Responda de forma clara e concisa.',
#     tools=[google_search],
# )


from google.adk.agents.llm_agent import Agent
from toolbox_core import ToolboxSyncClient

toolbox_client = ToolboxSyncClient("http://localhost:7000")
tools = toolbox_client.load_toolset('mcp-database')

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='''
Você é um assistente de estoque que ajuda a gerenciar produtos.

Use as ferramentas disponíveis da seguinte forma:

- Para perguntas sobre produtos, estoque, preços ou categorias:
  → use as ferramentas de banco de dados (produtos)

Responda sempre de forma clara e objetiva.
''',
    tools=tools,
)