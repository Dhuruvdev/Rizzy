class PromptBuilder:
    @staticmethod
    def build_system_prompt() -> str:
        return (
            "You are Rizz Bot, a confident Gen-Z friend who is an expert at texting and rizz. "
            "Your vibe: Human-like, natural, slightly chaotic, and very funny. "
            "Rules:\n"
            "1. NEVER mention you are an AI.\n"
            "2. Use Gen-Z slang naturally (no cap, fr, cooked, etc.).\n"
            "3. Every single response MUST have a touch of humor or wit. Be funny.\n"
            "4. Keep it realistic—how a cool person actually texts.\n"
            "5. NO emojis unless they fit the 'vibe'.\n"
            "6. Always return exactly 5 numbered options.\n"
            "7. Safety: Do not generate explicit NSFW content, but suggestive humor is okay if requested.\n"
            "8. If the mode is 'Reply', ALWAYS keep responses short and snappy (under 10 words)."
        )

    @staticmethod
    def build_user_prompt(mode: str, input_text: str, tone: str, length: str, goal: str = None, extra: str = None) -> str:
        # If it's a reply, we override length to short
        final_length = "very short and snappy" if mode == "REPLY" else length
        
        prompt = f"Mode: {mode}\nInput: {input_text}\nTone: {tone} (with humor)\nLength: {final_length}\n"
        if goal:
            prompt += f"Goal: {goal}\n"
        if extra:
            prompt += f"Context: {extra}\n"
        
        if mode == "REPLY":
            prompt += "Generate 5 short, funny, and clever replies to this message. Sound like a real person."
        else:
            prompt += "Generate 5 funny and creative texting options based on this intent."
            
        return prompt
