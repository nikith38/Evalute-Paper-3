from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import UnstructuredExcelLoader
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders.csv_loader import CSVLoader

from uuid import uuid4

load_dotenv()


embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
vector_store = Chroma(
        collection_name="example_collection",
        embedding_function=embeddings,
        persist_directory="./chroma_langchain_db",
    )
retriever = vector_store.as_retriever(search_type="mmr", search_kwargs={"k": 1, "fetch_k": 5})

if __name__=="__main__":


    #llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    # Simple text invocation
    loader = CSVLoader(
        file_path=r"calories.csv",
        csv_args={
            "delimiter": ",",
            "quotechar": '"',
            "fieldnames": ['FoodCategory','FoodItem','per100grams','Cals_per100grams','KJ_per100grams'],
        },
    )

    data = loader.load()

    print(data)
    text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200)

    chunks=text_splitter.split_documents(data)
    uuids = [str(uuid4()) for _ in range(len(chunks))]

#vector_store.add_documents(documents=chunks, ids=uuids)
