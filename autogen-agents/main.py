from chat_config import chat_response,create_chat_client,create_agentframework_client
import asyncio
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent,UserProxyAgent
from autogen_agentchat.teams import RoundRobinGroupChat, SelectorGroupChat
from autogen_agentchat.conditions import MaxMessageTermination,TextMentionTermination
from autogen_agentchat.ui import Console
from autogen_ext.agents.web_surfer import MultimodalWebSurfer
import aiofile

load_dotenv()

async def main():
   agent_client= create_agentframework_client()

   web_surfer_agent= MultimodalWebSurfer(
      name="WebSurfer",
      model_client= agent_client,
      headless=False,
      animate_actions=True
   )

   agent_team= RoundRobinGroupChat(participants=[web_surfer_agent],max_turns=3)

   await Console(agent_team.run_stream(task="Navigate to google and search for 'AutoGen frmaework Python'"
   "Then summarize what you find"))

   await web_surfer_agent.close()
   await agent_client.close()

if __name__=="__main__":
   asyncio.run(main())
