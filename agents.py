from crewai import Agent, LLM

llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0.2
)

researcher = Agent(
    role="AI Researcher",
    goal="Explain technical topics clearly and accurately.",
    backstory="You are an experienced AI researcher.",
    llm=llm,
    verbose=True
)