from langchain_core.output_parsers import StrOutputParser
from prompts.extract_prompt import extract_prompt

def build_extract_chain(llm):
    return extract_prompt | llm | StrOutputParser()