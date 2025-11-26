from google.adk.agents import LlmAgent
from google.adk.models import Gemini
from google.adk.tools import google_search

from ..config.retry_config import retry_config
from ..tools.rss_reader import get_google_news_rss
from ..tools.date_tool import get_current_date
from ..tools.chart_reader import get_yahoo_chart_data, get_yahoo_chart_data_period


search_agent = LlmAgent(
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    name='search_agent',
    description='A search agent which search for details',
    instruction='Search for details for a given topic to provide more information',
    tools=[
        google_search
    ]
)

news_agent = LlmAgent(
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    name='news_agent',
    description='An summery agent for google news.',
    instruction='Summery news for the needed timeframe for the corresponding stock or market. If no timeframe is specified,'
                'summerize the last seven days. Keep yourself short and concentrate of the most relevant information without unneeded white noise'
                'Use the get_article_from_google_news_link to extract the content of an article you got from '
                'get_google_news_rss, if a headline seems to be relevant for you to get more information'
                'Check always the content of the newest article you find',
    tools=[
        get_google_news_rss
    ]
)

chart_agent = LlmAgent(
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    name='chart_agent',
    description='A chart agent which has access to historical and current price data for a ticker',
    instruction='Get always the current day with get_current_date to make sure which day it is, to use this information for further decisions.'
                'Use the chart_reader tools to get chart information for a given ticker. Provide all needed information for the requested timeframe.'
                'get_yahoo_chart_data gives you the chart data for a start and end date. Both must be a different value. It is based on the Yahoo finance API'
                'get_yahoo_chart_data_period gives you the chart data for a period, so you can also use it for today information. It is based on the Yahoo finance API'
                'Both tools takes an interval value, with this you can choose between the interval for each datasets',
    tools=[
        get_current_date,
        get_yahoo_chart_data,
        get_yahoo_chart_data_period
    ]
)