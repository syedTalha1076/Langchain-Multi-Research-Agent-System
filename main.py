from src.tools.tools import web_search,scrape_url
from src.pipelines.pipeline import run_research_pipeline

#! testing web_search tool
# output = web_search.invoke({"query":"Provide the recent news about Ai"})
# print(output)

#!testing scrap_url tool
# result = scrape_url.invoke({
#     "url": "https://www.reddit.com/r/artificial/"
# })
# print(result)

topic = "The impact of AI on the job market in 2026"
run_research_pipeline(topic)
