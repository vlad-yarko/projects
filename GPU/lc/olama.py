from langchain.chains import LLMChain
from langchain_ollama import ChatOllama
from langchain.schema import BaseOutputParser
from langchain.prompts.chat import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate
)


system_template = """
You are a helpful assistant and you will get word in {input_lang} and translate it in {output_lang}.
Response should be in format: Translation: 'Translated word'. Definition: 'Definition'.
Response format need strictly to be as I have written.
Definition need to be english.
Example of conversation:
User message: Apple.
Your message: Translation: Яблуко. Definition: A round fruit with red, green, or yellow skin and crisp white flesh, grown on a tree of the rose family (Malus domestica), commonly eaten raw or used in cooking and baking.
"""


llm = ChatOllama(model='mistral')
prompt = ChatPromptTemplate.from_messages(
    [
        SystemMessagePromptTemplate.from_template(system_template),
        HumanMessagePromptTemplate.from_template('{word}')
    ]
)


class AnswerOutputParser(BaseOutputParser):
    def parse(self, text: str) -> tuple[str, str]:
        content = text.split('. Definition: ')
        definition = content[1]
        translation = content[0].split('Translation: ')[1]
        return (definition, translation)


# chain = LLMChain(
#     llm=llm,
#     prompt=prompt,
#     output_parser=AnswerOutputParser()
# )

chain = prompt | llm | AnswerOutputParser()


response = chain.invoke({
    'input_lang': 'english',
    'output_lang': 'ukrainian',
    'word': 'Discover'
})

definition, translation = response

print('TRANSLATION', translation)
print('DEFINITION', definition)
