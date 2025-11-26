from google.adk.agents import LlmAgent
from google.adk.models import Gemini
from google.adk.tools import AgentTool

from ..config.retry_config import retry_config
from .gathering_department import chart_agent, search_agent, news_agent
from ..tools.date_tool import get_current_date


chart_analyzing_agent = LlmAgent(
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    name='chart_analyzing_agent',
    description='You are a chart analyzing agent. Your job is, to analyze chart data based on technical indicators.',
    instruction='Analyze the chart data for technical indicators. Concentrate on technical facts for chart analysis.'
                'Use different methods to find patterns to be able to give clear technical statements about the chart.',
    tools=[
        AgentTool(agent=chart_agent),
        AgentTool(agent=search_agent),
        get_current_date
    ]
)

news_analyzing_agent = LlmAgent(
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    name='news_analyzing_agent',
    description='You are a news analyzing agent. Your job is, to analyze news and their impact on the stock price',
    instruction='Analyze the news and try to give a clear statement, how these news have and will have impact on the stock price.',
    tools=[
        AgentTool(agent=news_agent),
        AgentTool(agent=search_agent),
        get_current_date
    ]
)