from langchain_core.prompts import PromptTemplate

explain_prompt = PromptTemplate(
    input_variables=["score", "match_data"],
    template="""
You are an AI recruiter explaining your evaluation.

Given:
- Candidate score
- Matching analysis

Explain clearly:
- Why this score was assigned
- Strengths of the candidate
- Weaknesses / missing skills

Rules:
- Be factual and based only on provided data
- Do NOT assume anything
- Keep explanation clear and structured

Return format:

Explanation:
- Strengths: ...
- Weaknesses: ...
- Final Reason: ...

Score: {score}

Match Data:
{match_data}
"""
)