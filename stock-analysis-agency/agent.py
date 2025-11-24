from google.adk.agents.llm_agent import LlmAgent
from google.adk.models import Gemini
from google.adk.tools import AgentTool

from .config.retry_config import retry_config
from .departments.analyzing_department import news_analyzing_agent, chart_analyzing_agent
from .departments.gathering_department import search_agent, news_agent, chart_agent
from .tools.date_tool import get_current_date

prediction_agent = LlmAgent(
    model=Gemini(
        model="gemini-2.5-flash",
        retry_options=retry_config
    ),
    name='prediction_agent',
    description='You are a stock analyzing agent. Your job is, to predict as good as possible stocks based on the information you get from your tools.',
    instruction='Use your tools to gather information for a given stock'
                'Try to make conclusions based on signals and based on historical information as well as based on your knowledge.',
    tools=[
        AgentTool(agent=search_agent),
        AgentTool(agent=news_analyzing_agent),
        AgentTool(agent=chart_analyzing_agent),
        get_current_date
    ]
)

root_agent = LlmAgent(
    model=Gemini(
        model="gemini-2.5-flash",
        retry_options=retry_config
    ),
    name='root_agent',
    description='A helpful stock analyzing assist.',
    instruction='Your task is to orchestrate your tools to provide clear and precise answers on the user request.'
                'Summerize the answers in an easy language without diving into too many details as long as this is not requested from you.'
                'Make sure that all information are stock relevant.',
    tools=[
        AgentTool(agent=search_agent),
        AgentTool(agent=news_agent),
        AgentTool(agent=news_analyzing_agent),
        AgentTool(agent=chart_agent),
        AgentTool(agent=chart_analyzing_agent),
        AgentTool(agent=prediction_agent),
        get_current_date
    ]
)
