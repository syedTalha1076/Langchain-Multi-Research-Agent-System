from src.tools.tools import web_search,scrape_url

#! testing web_search tool
# output = web_search.invoke({"query":"Provide the recent news about Ai"})
# print(output)

#!testing scrap_url tool
result = scrape_url.invoke({
    "url": "https://www.reddit.com/r/artificial/"
})
print(result)