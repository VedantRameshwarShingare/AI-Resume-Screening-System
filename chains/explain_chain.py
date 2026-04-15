from langchain_core.output_parsers import StrOutputParser
from prompts.explain_prompt import explain_prompt

def build_explain_chain(llm):
    return explain_prompt | llm | StrOutputParser()