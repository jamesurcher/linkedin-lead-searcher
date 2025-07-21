# LinkedIn Lead Search Agent

## Overview

This is a web application that generates personalized summaries and interesting facts about individuals based on their LinkedIn profiles. By simply entering a person's name, the app searches for their LinkedIn profile, scrapes relevant information, and uses AI to generate a concise summary and two interesting facts. This tool is ideal for sales, networking, or any scenario where you want a quick, insightful introduction to someone new.

## Features
- **Automated LinkedIn Profile Lookup:** Finds a person's LinkedIn profile URL using AI and web search tools.
- **Profile Data Extraction:** Scrapes public information from the LinkedIn profile.
- **AI-Powered Summarization:** Uses OpenAI's GPT-4.1-mini to generate a short summary and two interesting facts about the person.
- **Simple Web Interface:** Enter a name and instantly receive a summary, facts, and profile picture.

## How It Works
1. **User Input:** Enter a full name in the web form.
2. **Profile Lookup:** The agent uses AI and search tools to find the LinkedIn profile URL for the given name.
3. **Data Scraping:** The profile URL is used to scrape public data from LinkedIn (via a third-party API).
4. **Summarization:** The scraped data is sent to an LLM, which returns a summary and two interesting facts.
5. **Display:** The results (summary, facts, and profile picture) are shown in the web interface.

## Architecture

```
User → Web UI (Flask) → Core Logic → LinkedIn Lookup Agent → Tavily Search → LinkedIn Scraper → LLM Summarizer → Web UI
```

### Key Components
- **app.py:** Flask web server; handles routes and user interaction.
- **templates/index.html:** Frontend UI for user input and displaying results.
- **icebreaker.py:** Orchestrates the lookup, scraping, and summarization process.
- **agents/linkedin_lookup_agent.py:** Uses AI and Tavily search to find LinkedIn profile URLs.
- **third_parties/linkedin.py:** Scrapes LinkedIn profile data using a third-party API.
- **output_parsers.py:** Defines the output format for summaries and facts.
- **tools/tools.py:** Implements the Tavily search tool for profile lookup.

## Setup & Usage

1. **Clone the repository:**
   ```bash
   git clone <repo-url>
   cd Linkedin-Lead-Search
   ```
2. **Install dependencies:**
   Use pipenv or pip to install required packages (see `Pipfile`).
   ```bash
   pipenv install
   # or
   pip install -r requirements.txt
   ```
3. **Set environment variables:**
   - `OPENAI_API_KEY`: Your OpenAI API key
   - `SCRAPIN_API_KEY`: API key for the LinkedIn scraping service
   - (Optional) Other keys as needed for Tavily or other integrations

4. **Run the app:**
   ```bash
   python app.py
   ```
   The app will be available at `http://localhost:5001`.

## Example
1. Enter a name (e.g., "James Andoh") in the web form.
2. The app finds their LinkedIn profile, scrapes data, and generates a summary and facts.
3. Results are displayed instantly, including a profile picture if available.

## Notes
- This tool is for educational/demo purposes. Respect privacy and LinkedIn's terms of service.
- The scraping component relies on a third-party API and may require a paid key.
- The AI summarization uses OpenAI's GPT-4.1-mini via the LangChain framework.

## License
See [LICENSE](LICENSE).