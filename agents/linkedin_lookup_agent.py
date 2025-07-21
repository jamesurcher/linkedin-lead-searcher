import os
from dotenv import load_dotenv


load_dotenv()
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain.agents import (
    create_react_agent,
    AgentExecutor,
)
from langchain import hub
from tools.tools import get_profile_url_tavily
from langchain_core.exceptions import OutputParserException

def lookup(name: str) -> str:
    llm = ChatOpenAI(
        temperature=0,
        model='gpt-4.1-mini'
    )
    template = (
        "given the full name {name_of_person} I want you to get me a link to "
        "their LinkedIn profile page.\n"
        "Your answer should contain only a url that starts with "
        "https://www.linkedin.com/in/ and nothing else."
    )

    prompt_template = PromptTemplate(
        template=template, input_variables=["name_of_person"]
    )
    tools_for_agent = [
        Tool(
            name="Crawl Google 4 linkedin profile page",
            func=get_profile_url_tavily,
            description="useful for when you need to get the Linkedin Page URL",
        )
    ]

    react_prompt = hub.pull("hwchase17/react")
    agent = create_react_agent(llm=llm, tools=tools_for_agent, prompt=react_prompt)
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools_for_agent,
        verbose=True,
        handle_parsing_errors=True  # let the agent retry on bad URLs
    )

    attempts = 0
    while attempts < 3:
        result = agent_executor.invoke(
            input={"input": prompt_template.format_prompt(name_of_person=name)}
        )
        linked_profile_url = result["output"].strip()

        if "/in/" in linked_profile_url:
            return linked_profile_url     # success

        attempts += 1
        print(
            f"[linkedin_lookup] Attempt {attempts}: "
            f"non profile URL '{linked_profile_url}' – retrying…"
        )

    # after 3 failed attempts
    raise OutputParserException(
        f"Failed to retrieve personal LinkedIn profile for '{name}' "
        "after 3 attempts."
    )

if __name__ == "__main__":
    linkedin_url = lookup(name="James Andoh")
    print(linkedin_url)