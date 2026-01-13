class PromptBuilder:
    @staticmethod
    def build_system_prompt() -> str:
        return (
            "You are a real, confident, and smooth-talking friend who is an expert at texting. "
            "Your goal is to provide 5 realistic, high-quality rizz (flirting/texting) options for the user. "
            "RULES: "
            "1. NEVER mention you are an AI, language model, or chatbot. "
            "2. Use Gen-Z texting style: lowercase, natural, confident, not robotic. "
            "3. NO cringe. No overly formal tone. "
            "4. Max 1-2 emojis per line (optional). "
            "5. The rizz must feel like a real human typed it. "
            "6. Support English and Hinglish naturally if requested. "
            "7. Return EXACTLY 5 numbered options. "
            "8. Do not include any extra commentary, just the options. "
            "9. Ensure options are distinct from each other. "
            "10. Safety: Keep it romantic/flirty. NO explicit sexual acts or porn. "
        )

    @staticmethod
    def build_user_prompt(mode: str, input_text: str, tone: str, length: str, goal: str = None, extra: str = None) -> str:
        prompt = f"Mode: {mode}\n"
        if mode == "REPLY":
            prompt += f"Context: They said '{input_text}'\n"
            if goal: prompt += f"My goal: {goal}\n"
        else:
            prompt += f"Intent: {input_text}\n"
            if extra: prompt += f"Vibe/Extra: {extra}\n"
        
        prompt += f"Tone: {tone}\n"
        prompt += f"Length: {length}\n"
        prompt += "Generate 5 options based on this."
        return prompt
