from langchain_core.prompts import PromptTemplate

score_prompt = PromptTemplate(
    input_variables=["match_data"],
    template="""
You are an AI recruiter scoring a candidate.

Based on the match analysis below, assign a score from 0 to 100.

Scoring Guidelines:
- Strong match (most skills present) → 80–100
- Moderate match → 50–79
- Weak match → 0–49

Rules:
- Base score ONLY on matching and missing skills
- Do NOT assume any additional information
- Be consistent

Return ONLY a number between 0 and 100.

Match Data:
{match_data}
"""
)