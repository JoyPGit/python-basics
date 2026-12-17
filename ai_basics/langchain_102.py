from langchain.agents import create_agent
from langchain_core.tools import create_retriever_tool

from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

load_dotenv()

# Simple RAG

embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

texts = [
    "Apple makes very good computers",
    "I believe Apple is Innovative",
    "I love apples",
    "I am a fan of macbooks",
    "I enjoy oranges",
    "I like Lenovo Thinkpad",
    "I think pears taste very good",
]

vector_store = FAISS.from_texts(texts, embedding=embeddings)
# k = 7, top 7
# print(vector_store.similarity_search("Apples are my favourite food", k=7))
# print(vector_store.similarity_search("Linux is a great OS", k=7))
"""
Result of above 
[Document(id='e131aec1-a965-4c24-beb7-bb9f8bf6d77d', metadata={}, page_content='I love apples'), Document(id='37d11063-919d-4dd7-9acb-0b7f88d77a0d', metadata={}, page_content='I think pears taste very good'), Document(id='f79ecd42-57c7-4f63-a371-90ed1bee6ba7', metadata={}, page_content='I enjoy oranges'), Document(id='302dbaee-e0aa-4ef1-a24e-a1d620efc780', metadata={}, page_content='Apple makes very good computers'), Document(id='d2925c12-6b3a-402e-af25-c16327efbeca', metadata={}, page_content='I am a fan of macbooks'), Document(id='d5f976aa-b58b-4ef4-b5d7-330e7f6c9c53', metadata={}, page_content='I believe Apple is Innovative'), Document(id='7f01e08a-eafe-4fa9-8eac-c8c11697ca53', metadata={}, page_content='I like Lenovo Thinkpad')]
[Document(id='302dbaee-e0aa-4ef1-a24e-a1d620efc780', metadata={}, page_content='Apple makes very good computers'), Document(id='7f01e08a-eafe-4fa9-8eac-c8c11697ca53', metadata={}, page_content='I like Lenovo Thinkpad'), Document(id='d2925c12-6b3a-402e-af25-c16327efbeca', metadata={}, page_content='I am a fan of macbooks'), Document(id='d5f976aa-b58b-4ef4-b5d7-330e7f6c9c53', metadata={}, page_content='I believe Apple is Innovative'), Document(id='e131aec1-a965-4c24-beb7-bb9f8bf6d77d', metadata={}, page_content='I love apples'), Document(id='37d11063-919d-4dd7-9acb-0b7f88d77a0d', metadata={}, page_content='I think pears taste very good'), Document(id='f79ecd42-57c7-4f63-a371-90ed1bee6ba7', metadata={}, page_content='I enjoy oranges')]

"""
retriever = vector_store.as_retriever(search_kwargs={'k': 3})

retriever_tool = create_retriever_tool(retriever, name='search_texts',
                                       description='Search the above texts for '
                                                   'information')

agent = create_agent(
    model='gpt-4.1-mini',
    tools = [retriever_tool],
    system_prompt="you are helpful assistant for questions about Macs, apples or laptops. "
                  "First call the search tool to retrieve context and answer sufficiently."
                  "Maybe you have to use it multiple times before answering"
)

result = agent.invoke({
    "messages":[{"role":"user",
                 "content":"What three fruits does the person like and "
                           "what three does he dislike"}]
})

print(result["messages"][-1])
print(result["messages"][-1].content)