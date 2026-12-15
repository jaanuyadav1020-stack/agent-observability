
import asyncio
import os

from dotenv import load_dotenv
from groq import Groq
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langfuse import get_client

load_dotenv()

groq = Groq(api_key=os.environ["GROQ_API_KEY"])
langfuse = get_client()

MODEL = os.getenv(
    "GROQ_MODEL",
    "llama-3.3-70b-versatile"
)

SERVER = StdioServerParameters(
    command="python",
    args=["-m", "app.mcp_server"],
)

async def answer_question(question: str) -> dict:
    with langfuse.start_as_current_observation(
        as_type="agent",
        name="support-agent"
    ) as root:

        root.update(input={"question": question})

        async with stdio_client(SERVER) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()

                with langfuse.start_as_current_observation(
                    as_type="tool",
                    name="mcp-search"
                ) as tool_span:

                    tools = await session.list_tools()

                    result = await session.call_tool(
                        "search_knowledge",
                        {"query": question}
                    )

                    context = "\n".join(
                        item.text
                        for item in result.content
                        if hasattr(item, "text")
                    )

                    tool_span.update(
                        output={
                            "tool": "search_knowledge",
                            "result": context
                        }
                    )

        with langfuse.start_as_current_observation(
            as_type="generation",
            name="groq-generation"
        ) as generation:

            response = groq.chat.completions.create(
                model=MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Answer using the supplied context. "
                            "If the context does not contain the "
                            "answer, say you do not know."
                        )
                    },
                    {
                        "role": "user",
                        "content": (
                            f"Question: {question}\n"
                            f"Context: {context}"
                        )
                    }
                ],
                temperature=0,
                max_tokens=150
            )

            answer = response.choices[0].message.content

            usage = response.usage

            generation.update(
                model=MODEL,
                input={
                    "question": question,
                    "context": context
                },
                output=answer,
                usage_details={
                    "input": usage.prompt_tokens,
                    "output": usage.completion_tokens,
                    "total": usage.total_tokens
                }
            )

        root.update(output={"answer": answer})

        return {
            "answer": answer,
            "input_tokens": usage.prompt_tokens,
            "output_tokens": usage.completion_tokens
        }


if __name__ == "__main__":
    question = input("Enter your question: ")

    result = asyncio.run(answer_question(question))

    print("\nAgent response:")
    print(result["answer"])

    langfuse.flush()
