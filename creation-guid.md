## Installation
```bash
pip install -r requirements.txt
```

To create your first agent, perform the following. 
You can change the $GOOGLE_API_KEY to your own key, if you don't have this variable
```bash
adk create stock-analysis-agency --model gemini-2.5-flash-lite --api_key $GOOGLE_API_KEY
```

The web ui can be started like this:
```bash
adk web
```


Recommendation:
I recommend to create an .env file on the root directory level, so that all agents will have the settings you need.
In case of specific configurations, you can create an .env file for the corresponding agent package. 
It will override the general one