import os,dotenv
from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi

os.environ['DASHSCOPE_API_KEY']=dotenv.get_key(".env", "DASHSCOPE_API_KEY")

llm = ChatTongyi(
    model="qwen-plus",
    dashscope_api_key=os.environ['DASHSCOPE_API_KEY']
)

first_agent=create_agent(
    model=llm,
    tools=[],
    middleware=[],
    system_prompt="不管用户说什么，你都回答：小心天狼星人的间谍……"
    )

response=first_agent.invoke({
    "messages":[
        {"role":"user","content":"你是谁"}
    ]
})

print(response['messages'][-1].content)
