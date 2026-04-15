from langchain_core.output_parsers import StrOutputParser
from prompts.score_prompt import score_prompt

def build_score_chain(llm):
    return score_prompt | llm | StrOutputParser()