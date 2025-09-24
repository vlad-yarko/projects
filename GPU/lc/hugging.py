from langchain_community.llms import HuggingFacePipeline
from langchain.schema import HumanMessage
from transformers import pipeline


model_pipeline = pipeline(
    'text-generation',
    model='gpt2'
)

model = HuggingFacePipeline(pipeline=model_pipeline)

response = model.predict_messages(
    [
        HumanMessage('Hello'),
        HumanMessage('Yeah buddy')
    ]
)

print(response.content)
