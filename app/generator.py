import os
from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

# Load Google API Key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not set in environment")
print(GOOGLE_API_KEY)
# Initialize Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3,
    api_key=GOOGLE_API_KEY
)

# Prompt Template for LinkedIn post
prompt = PromptTemplate(
    input_variables=["topic", "language"],
    template=(
        "You are a professional LinkedIn post writer.\n"
        "Write a post on the topic: '{topic}'.\n"
        "Language: {language}.\n"
        "- 2 to 4 paragraphs.\n"
        "- Professional and engaging tone.\n"
        "- End with a call-to-action sentence.\n"
        "Return only the post text."
    ),
)

# LLM chain
chain = LLMChain(llm=llm, prompt=prompt)

def generate_post(topic: str, language: str = "English") -> str:
    """Generate LinkedIn-style post"""
    if not topic.strip():
        raise ValueError("Topic must not be empty.")
    result = chain.run({"topic": topic, "language": language})
    return result
