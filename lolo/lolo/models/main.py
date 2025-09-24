from transformers import pipeline, AutoTokenizer


model = pipeline('text-generation', model='gpt2')
tokenizer = AutoTokenizer.from_pretrained('gpt2')


response = model('We are')


print(response)
