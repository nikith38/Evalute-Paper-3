from rag import retriever
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

def rag_query(query):
    template=PromptTemplate(
    template="""You are an helpful assitant that can answer queries on nutrition,excersice and fitness.
    You have to strictly answer only from the context only.
    {context} \n

    User Query is {query} /n,
    Answer only from the context.If the answer is not present in the context,Respond with I Dont Know""",
    input_variables=["context","query"])

    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    context=retriever.invoke(query)
    chain=template | llm
    response=chain.invoke({"query":query,"context":context})
    return response.content

#rag_query("Tell me about Canned Apricots")
