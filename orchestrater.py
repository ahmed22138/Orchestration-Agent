from agents import Agent, function_tool,Runner
from connect import config
# Dummy specialist agents
async def macro_analysis(input): return "Economy looks strong after rate cut."
async def fundamental_analysis(input): return "GOOGL fundamentals solid (revenue growth)."
async def quant_analysis(input): return "Charts suggest price target around $175."

# Wrap them as tools
macro_tool = function_tool(macro_analysis)
fund_tool = function_tool(fundamental_analysis)
quant_tool = function_tool(quant_analysis)

# Head PM Agent orchestrating
pm_agent = Agent(
    name="Portfolio Manager",
    tools=[macro_tool, fund_tool, quant_tool],
    instructions="Collect results from all analysts and write one clear investment report."
)

# Example question
question = "How would rate cuts affect GOOGL by year end?"
async def main():
 result = await Runner.run(pm_agent,question,run_config=config)
 print(result)

if __name__ == "__main__":
 import asyncio
 asyncio.run(main())