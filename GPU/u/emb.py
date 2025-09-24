from sentence_transformers import SentenceTransformer


embed_model = SentenceTransformer('all-MiniLM-L6-v2')

print(embed_model.encode('This is a cat'))
