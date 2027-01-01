from chat_config import chat_response,create_chat_client,create_agentframework_client
import asyncio
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent,UserProxyAgent
from autogen_agentchat.teams import RoundRobinGroupChat, SelectorGroupChat
from autogen_agentchat.conditions import MaxMessageTermination,TextMentionTermination
from autogen_agentchat.ui import Console

load_dotenv()

async def main():
    #user_input= input("\n You: ")
    #prompt= f"""You are a chat assistant who answer 
    #user questions in short in
    #less than 100 words.
    #User:
    #{user_input}
    #"""
    #answer= chat_response(prompt)
    #print(answer)
    
    agentframework_client= create_agentframework_client()

   # assistant= AssistantAgent(name="MathTutor",model_client=agentframework_client,
   #                        system_message="""You are helpful math tutor. Help the user solve math problem step by step
   #                        ONLY user_proxy says 'THANKS DONE' or similar , acknowledge and say 'LESSON COMPLETED' to end session.""")
    """
        user_proxy= UserProxyAgent(name="Student")

    team= RoundRobinGroupChat(participants=[user_proxy, assistant],
                              termination_condition=TextMentionTermination("LESSON COMPLETED"))

    await Console(team.run_stream(task="I need help with algebra problem can you help me solve "))
    """
    researcher= AssistantAgent(name="ResearchAgent",model_client=agentframework_client,
                               system_message="You are a research agent. Your role is to gather information and provide research findings on the topic"
                               "Don't write articles or create content- just provide research data and facts")

    writer= AssistantAgent(name="WriterAgent",model_client=agentframework_client,
                           system_message="You are a writer. Your role is to take the research information and "
                           "create a well-written articles. Wait for research to be provided, then write the content")

    critic= AssistantAgent(name="CriticAgent",model_client=agentframework_client,
                           system_message="You are a critic, Review written contentand provide feedback"
                           "Say 'TERMINATE' when satisfied with the final result")

    text_terminate= TextMentionTermination("TERMINATE")
    max_message= MaxMessageTermination(10)
    termination= text_terminate | max_message
    team= SelectorGroupChat(participants=[critic,writer,researcher],
                      model_client=agentframework_client, termination_condition=termination,
                      allow_repeated_speaker=True)
    
    await Console(team.run_stream(task="Research on the gen ai jobs trends in good companies like JP Morgan, Barclays and write brief article on what skills they need"))

if __name__=="__main__":
   asyncio.run(main())
