from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_chroma import Chroma
from langchain_ollama import OllamaLLM

embeddings = SentenceTransformerEmbeddings(model_name='all-MiniLM-L6-v2')

vector_store = Chroma(
    collection_name='rag_data',
    embedding_function=embeddings,
    persist_directory='./chroma_db'
)

prompt = ChatPromptTemplate.from_template("""
You are a helpful assistant that can answer question about the blog post on prompt engineering.
Use the following pieces of retrieved context to answer the question. If you don't know the answer, just say "I don't know".
Question: {question}
Context: {context}
Answer:
""")

model = OllamaLLM(model='mistral')

question = 'What is prompt engineering'

retrieved_docs = vector_store.similarity_search(question, k=3)
docs_content = '\n'.join(doc.page_content for doc in retrieved_docs)

augmented_prompt = prompt.invoke({'question': question, 'context': docs_content})

response = model.invoke(augmented_prompt)

print(response)
