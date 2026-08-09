def remove_cache_breakpoint():
    try:
        from crewai.llms import cache

        original = cache.mark_cache_breakpoint

        def patched_mark_cache_breakpoint(messages, *args, **kwargs):
            result = original(messages, *args, **kwargs)

            if result:
                for message in result:
                    if isinstance(message, dict):
                        message.pop("cache_breakpoint", None)

            return result

        cache.mark_cache_breakpoint = patched_mark_cache_breakpoint

        print("CrewAI cache_breakpoint patch applied.")

    except Exception as e:
        print("Patch failed:", e)