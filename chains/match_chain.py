from langchain_core.output_parsers import StrOutputParser
from prompts.match_prompt import match_prompt

def build_match_chain(llm):
    return match_prompt | llm | StrOutputParser()