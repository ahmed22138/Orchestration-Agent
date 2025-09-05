from agents import Agent, Runner
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from connect import config



# ----- Step 1: Define Agents -----
research_agent = Agent(
    name="Research Agent",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
    You are a research specialist. 
    - Use tools like web search or file retrieval to gather accurate information.
    - Output must be a structured summary of key points.
    """,
)

writer_agent = Agent(
    name="Writer Agent",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
    You are a professional blog writer.
    - Take the research summary as input.
    - Write a clear, engaging blog article with sections: intro, body, and conclusion.
    """,
)

critic_agent = Agent(
    name="Critic Agent",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
    You are a strict editor.
    - Evaluate the blog article based on clarity, structure, and correctness.
    - If it needs improvement, give direct feedback and suggestions.
    - If it's good, approve it.
    """,
)

# ----- Step 2: Orchestration Logic -----
async def orchestrate_task(user_prompt: str):
    print("🔎 Running Research Agent...")
    research_result = await Runner.run(research_agent, user_prompt, run_config=config)

    print("\n✍️ Running Writer Agent...")
    blog_draft = await Runner.run(writer_agent, research_result.final_output, run_config=config)

    # Run in loop until critic approves
    while True:
        print("\n🧐 Running Critic Agent...")
        feedback = await Runner.run(critic_agent, blog_draft.final_output, run_config=config)

        if "approved" in feedback.final_output.lower():
            print("\n✅ Final Article Approved!")
            return blog_draft.final_output
        else:
            print("\n🔄 Re-writing with feedback...")
            blog_draft = await Runner.run(writer_agent, f"{blog_draft.final_output}\n\nFeedback: {feedback.final_output}", run_config=config)

# ----- Step 3: Run Example -----
if __name__ == "__main__":
    import asyncio
    final_article = asyncio.run(orchestrate_task("Write about the future of AI in healthcare"))
    print("\n\n📄 Final Blog Article:\n", final_article)
