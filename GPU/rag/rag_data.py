# import os
import bs4
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
# from langchain_ollama import OllamaEmbeddings


# os.environ["USER_AGENT"] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 LangChainBot/0.1 (+https://github.com/Vlad-Yarko/)"
EMBEDDING_MODEL_NAME = 'all-MiniLM-L6-v2'
embeddings = SentenceTransformerEmbeddings(model_name=EMBEDDING_MODEL_NAME)

bs4_stainer = bs4.SoupStrainer(class_=('post-header', 'post-content', 'post-title'))


loader = WebBaseLoader(
    web_paths=('https://lilianweng.github.io/posts/2023-03-15-prompt-engineering/', ),
    bs_kwargs={
        'parse_only': bs4_stainer
    }
)

docs = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    add_start_index=True
)

chunks = text_splitter.split_documents(docs)

# print('AMOUNT OF CHUNKS', len(chunks))


vector_store = Chroma(
    collection_name='rag_data',
    embedding_function=embeddings,
    persist_directory='./chroma_db'
)

ids = vector_store.add_documents(chunks)
