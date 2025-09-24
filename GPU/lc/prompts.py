from langchain_huggingface import HuggingFacePipeline
from langchain.prompts.chat import ChatPromptTemplate
from transformers import pipeline


model_pipeline = pipeline(
    'question-answering',
    model='bert-large-uncased-whole-word-masking-finetuned-squad'
)

model = HuggingFacePipeline(pipeline=model_pipeline)


chat_prompts = ChatPromptTemplate.from_messages(
    [
        ('system', 'I will tell you {input_lang} words and you translate them in {output_lang}'),
        ('ai', "Okay bro, I'm ready"),
        ('human', '{word}')
    ]
)

messages = chat_prompts.from_messages(
    input_lang='english',
    output_lang='ukranian',
    word='Blue'
)


response = model.predict_messages(messages)

print(response)
