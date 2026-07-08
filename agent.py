from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

def invoke_agent(message: str):
    response = llm.invoke(message)
    return response.content