import litellm

# Save original completion function
_original_completion = litellm.completion


def patched_completion(*args, **kwargs):
    messages = kwargs.get("messages")

    if messages:
        for message in messages:
            if isinstance(message, dict):
                message.pop("cache_breakpoint", None)

    return _original_completion(*args, **kwargs)


# Apply patch
litellm.completion = patched_completion

print("✅ LiteLLM cache_breakpoint patch applied.")

from crewai import Crew, Process
from agents import researcher
from tasks import research_task


crew = Crew(
    agents=[researcher],
    tasks=[research_task],
    process=Process.sequential,
    verbose=True
)

result = crew.kickoff()

print("\n==============================")
print("FINAL RESULT")
print("==============================\n")
print(result)