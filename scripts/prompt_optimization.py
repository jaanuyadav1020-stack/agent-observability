
import os
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL")

if not api_key or not model:
    raise ValueError("Check GROQ_API_KEY and GROQ_MODEL in your .env file")

client = Groq(api_key=api_key)

question = "What is the refund policy?"

# BEFORE: Original longer prompt
original_prompt = """
You are a helpful customer support AI assistant.
Your responsibility is to answer customer questions accurately,
clearly, politely, and professionally.

Read the user's question carefully.
Understand what information the user is requesting.
Use the available support knowledge to answer the question.
Do not invent information or make unsupported claims.
If the required information is not available, clearly say
that you do not know the answer.
Keep your answer relevant to the user's question.
Avoid unnecessary explanations and repeated information.
Always use simple language that customers can understand.
Be polite and maintain a professional customer support tone.
"""

# AFTER: Optimized shorter prompt
optimized_prompt = """
You are a customer support assistant.
Answer accurately and politely using available support knowledge.
Never invent facts. If information is missing, say you don't know.
Keep answers clear, relevant, and concise.
"""

def run_test(label, system_prompt):
    print("\n" + "=" * 55)
    print(label)
    print("=" * 55)

    print("\nSYSTEM PROMPT:")
    print(system_prompt)

    start_time = time.perf_counter()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        temperature=0,
        max_completion_tokens=150
    )

    latency = (time.perf_counter() - start_time) * 1000

    usage = response.usage

    print("\nQUESTION:", question)
    print("\nGENERATED ANSWER:")
    print(response.choices[0].message.content)

    print("\nTOKEN USAGE:")
    print("Input tokens:", usage.prompt_tokens)
    print("Output tokens:", usage.completion_tokens)
    print("Total tokens:", usage.total_tokens)
    print(f"Latency: {latency:.2f} ms")

    return {
        "input": usage.prompt_tokens,
        "output": usage.completion_tokens,
        "total": usage.total_tokens,
        "latency": latency
    }


if __name__ == "__main__":
    original = run_test("BEFORE OPTIMIZATION", original_prompt)
    optimized = run_test("AFTER OPTIMIZATION", optimized_prompt)

    print("\n" + "=" * 55)
    print("COMPARISON")
    print("=" * 55)

    print(f"Original input tokens:  {original['input']}")
    print(f"Optimized input tokens: {optimized['input']}")

    if original["input"] > 0:
        reduction = (
            (original["input"] - optimized["input"])
            / original["input"]
        ) * 100
        print(f"Input token reduction: {reduction:.2f}%")

    print(f"Original total tokens:  {original['total']}")
    print(f"Optimized total tokens: {optimized['total']}")
