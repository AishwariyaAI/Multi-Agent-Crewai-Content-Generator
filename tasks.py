from crewai import Task
from agents import researcher

research_task = Task(
    description="""
    Explain Generative AI.

    Cover:
    1. What Generative AI is
    2. How it works
    3. Common applications
    4. Advantages
    5. Limitations

    Provide a clear technical explanation.
    """,
    expected_output="A structured explanation of Generative AI.",
    agent=researcher
)