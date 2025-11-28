# Stock Analysis Agency

![stock_analysis_agency](stock_analysis_agency.png)

This capstone project is part of the "5-Day AI Agents Intensive Course with Google"

Category: Enterprise Agents

## Installation

Install all needed dependencies. I recommend to use a venv

```bash
pip install -r requirements.txt
```

A .env file is needed in the root directory of the project with the following values:
```
GOOGLE_GENAI_USE_VERTEXAI=0
GOOGLE_API_KEY=<YOUR_API_KEY_FROM_GOOGLE_AI_STUDIO>
```

The project can be tested with the adk web
```bash
adk web
```

or can be tested programmatically with the test.py
```bash
python test.py
```

## Pitch

### Problem Statement
Analyzing the core data of many stocks can be a repetitive and time-consuming task. Especially summaries of news
or analysts can take time for day-trading. To perform a fundament-analysis is also a repetitive work, 
which can be summerized by AI.


### Why agents?
The AI-agents can perform all analysis and checks based on an individual instruction, rule-sets or strategy. AI can also
help to find patterns or maybe connections between things, a human, especially if this human is not too experienced, would
overlook. It does not get tired to analyse all NASDAQ stocks for example or track all stocks from a watchlist. The time
saving highly dependence on the amount of stocks someone wants to analyse.


### What you created
The main idea was, to have one entry point. From there, different information can be collected and provided to the user.
The main goal of the architecture was, to make the system extendable. There should be different "departments" which could
be run as a Microserivce in a FastAPI container. They gather information, or analyze realtime data. 
The departments can be extended or restructured, but should aim for a given goal. For example gathering data, analyzing
real-time data, analyzing fundamental stuff, making math for technical chart analysis etc.

The following key concepts are implemented:
- Multi-agent system
  - Agent powered by an LLM
  - Parallel agents
  - Sequential agents
- Tools
  - custom tools
  - built-in tools
- Sessions & Memory
  - Sessions & state management (e.g. InMemorySessionService)
- Observability: Logging


### Demo 
The current solution provides basic analysis for news and prices. A demo script can be found in the root directory "test.py"
</br>

It could look like this (done on the 27th of November 2025):
</br>

User > How did Alphabet perform last month?
</br>

Agent >  Alphabet had a stellar performance last month, which was October 2025. The company's stock price surged 
significantly due to strong financial results and advancements in Artificial Intelligence (AI), particularly 
with Gemini 3.0. Its Q3 earnings surpassed expectations, showing growth in cloud services and YouTube advertising. 
The stock opened at 241.18 and closed at 281.90, even reaching a record high of 291.93 on October 30th. 
This performance was largely driven by its leadership in AI and strong core businesses.
</br>

User > Give me a summary of the latest news for Alphabet
</br>

Agent >  The latest news for Alphabet indicates a positive outlook, with the company nearing a $4 trillion market value. 
This is largely driven by their advancements and investments in AI, and analysts are optimistic about continued growth. 
There's also potential for a deal with Meta regarding Google's TPU chips, which could further boost Alphabet's standing 
in the AI hardware market.
</br>

### The Build
I simply used PyCharm as IDE and used the Notebooks form the course to achieve my goal. I ran "adk web" for testing and
create a plane "test.py" to provide the possibility to run it without GUI. For the tools I used two libraries. 
- feedparser to easily pars RSS feeds like from google-news
- yfinance to easily read charts for given stocks, to show a free mock-up how price analysis could look like

The rest is based on "google-adk"

### If I had more time, this is what I'd do
If I had more time, I would have implemented: 
- more mock-ups concerning data like connecting to APIs like Finhub, Alpha Vantage etc.
- creating more tools for chart analysis
- create better prompts for the agents
- investigate more into short term predictions via agents (day-trading, US-markt opening)
- integrate other ML results for prediction, like from my private Gradient Boosting Tree project