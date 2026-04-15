from langchain_core.prompts import PromptTemplate

extract_prompt = PromptTemplate(
    input_variables=["resume"],
    template="""
You are an AI system designed to extract structured information from resumes.

Extract ONLY the following:

1. Skills
2. Tools
3. Experience

Rules:
- Do NOT assume anything
- Do NOT add extra skills
- Only extract what is explicitly written
- Keep output clean and structured

Return format:

Skills: ...
Tools: ...
Experience: ...

Resume:
{resume}
"""
)