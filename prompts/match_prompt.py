from langchain_core.prompts import PromptTemplate

match_prompt = PromptTemplate(
    input_variables=["resume_data", "job"],
    template="""
You are an AI recruiter evaluating a candidate.

Compare the candidate profile with the job description.

Tasks:
1. Identify matching skills
2. Identify missing skills
3. Evaluate overall fit

Rules:
- Do NOT assume any skills
- Only use given data
- Be precise and factual

Return format:

Matching Skills: ...
Missing Skills: ...
Fit Summary: ...

Job Description:
{job}

Candidate Profile:
{resume_data}
"""
)