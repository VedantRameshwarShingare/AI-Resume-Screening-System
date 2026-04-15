

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")   
os.environ["LANGCHAIN_PROJECT"] = "Resume-Screening-System"
os.environ["LANGCHAIN_ENDPOINT"] = "https://api.smith.langchain.com"


  

# Initialize LangSmith (no warning)
from langsmith import Client
client = Client()

print("LangSmith Connected ✅")


from langchain_groq import ChatGroq

llm = ChatGroq(model="llama-3.1-8b-instant")

from chains.extract_chain import build_extract_chain
from chains.match_chain import build_match_chain
from chains.score_chain import build_score_chain
from chains.explain_chain import build_explain_chain

# Load job description
with open("data/job_description.txt") as f:
    job = f.read()

# Initialize chains
extract_chain = build_extract_chain(llm)
match_chain = build_match_chain(llm)
score_chain = build_score_chain(llm)
explain_chain = build_explain_chain(llm)



from langsmith.run_helpers import traceable  

@traceable(name="Resume Pipeline")         
def run_pipeline(resume_file):
    print(f"\n\n==============================")
    print(f"Processing: {resume_file}")
    print(f"==============================")

    with open(resume_file) as f:
        resume = f.read()

    # Step 1: Extract
    resume_data = extract_chain.invoke({"resume": resume})
    print("\n--- Extracted Data ---")
    print(resume_data)

    # Step 2: Match
    match_data = match_chain.invoke({
        "resume_data": resume_data,
        "job": job
    })
    print("\n--- Matching Data ---")
    print(match_data)

    # Step 3: Score
    score_result = score_chain.invoke({
        "match_data": match_data
    })

    score_value = score_result.strip().replace("Score:", "").strip()

    print("\n--- Score ---")
    print(score_value)

    # Step 4: Explanation
    explanation = explain_chain.invoke({
        "score": score_value,
        "match_data": match_data
    })

    print("\n--- Explanation ---")
    print(explanation)




run_pipeline("data/resume_strong.txt")
run_pipeline("data/resume_avg.txt")
run_pipeline("data/resume_weak.txt")