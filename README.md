# LangChain Multi-Agent Research System

An AI-powered multi-agent research system built with LangChain. The system searches the web, extracts relevant information, generates a structured research report, and then evaluates the report using a critic chain.

## Features

- **Multi-Agent Architecture**: Specialized agents for searching, reading, writing, and critiquing
- **Automated Web Research**: Intelligent web search using Tavily API
- **Smart Content Extraction**: Web scraping with multiple fallback strategies
- **AI-Powered Report Generation**: Automatically generates structured research reports
- **Quality Evaluation**: Critic chain evaluates and scores generated reports
- **Interactive UI**: Streamlit-based web interface
- **Pipeline Orchestration**: Coordinates the complete research workflow

## Architecture

```text
                    ┌─────────────────────────────┐
                    │       Streamlit UI          │
                    │           app.py            │
                    └──────────────┬──────────────┘
                                   │
                                   ▼
                    ┌─────────────────────────────┐
                    │     Research Pipeline       │
                    │       pipeline.py            │
                    └──────────────┬──────────────┘
                                   │
                 ┌─────────────────┼─────────────────┐
                 │                 │                 │
                 ▼                 ▼                 ▼
          ┌────────────┐    ┌────────────┐    ┌────────────┐
          │   Search   │    │   Reader   │    │   Writer   │
          │   Agent    │    │   Agent    │    │   Chain    │
          └─────┬──────┘    └─────┬──────┘    └─────┬──────┘
                │                  │                 │
                └──────────────────┼─────────────────┘
                                   │
                                   ▼
                         ┌──────────────────┐
                         │   Tools Layer    │
                         │                  │
                         │ • web_search     │
                         │ • scrape_url     │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │  Critic Chain    │
                         │                  │
                         │ Score & Feedback  │
                         └──────────────────┘