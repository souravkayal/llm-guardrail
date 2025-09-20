import ollama
from pydantic import BaseModel, Field
from guardrails import Guard, register_validator
from guardrails.validator_base import Validator, ValidationResult

# --- Custom validator ---


@register_validator(name="only_sports", data_type="string")
class OnlySportsValidator(Validator):
    def validate(self, value: str, metadata) -> ValidationResult:
        sports_keywords = [
            "football", "soccer", "basketball", "cricket", "tennis",
            "baseball", "hockey", "athletics", "olympics", "rugby", "golf", "sports"
        ]
        if any(word.lower() in value.lower() for word in sports_keywords):
            return ValidationResult(valid=True)
        return ValidationResult(
            valid=False,
            error_message="❌ This application only answers sports-related questions."
        )

# --- Pydantic schema ---


class SportsAnswer(BaseModel):
    answer: str = Field(..., description="Assistant response about sports")


# --- Inline Guard YAML ---
guard_yaml = """
- name: answer
  type: string
  validators:
    - name: only_sports
"""

# --- Create Guard ---
guard = Guard.from_pydantic(SportsAnswer, guard_yaml)

# --- Function to call LLM ---


def ask_llm(question: str):
    try:
        result = guard(
            model="ollama/llama3",
            messages=[
                {"role": "system",
                    "content": "You are a sports expert. Only answer sports questions."},
                {"role": "user", "content": question}
            ],
            max_tokens=200,
            client=ollama,
        )
        # Access field as dict
        return result.validated_output["answer"]
    except Exception as e:
        return f"❌ Blocked: {str(e)}"


# --- Demo ---
if __name__ == "__main__":
    q1 = "Who won the FIFA World Cup in 2022?"
    print("Q:", q1)
    print("A:", ask_llm(q1))

    print("\n---\n")

    q2 = "What is the capital of France?"
    print("Q:", q2)
    print("A:", ask_llm(q2))
