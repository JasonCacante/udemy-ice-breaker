# from typing import Tuple
# from agents.linkedin_lookup_agent import lookup as linkedin_lookup_agent
# from agents.twitter_lookup_agent import lookup as twitter_lookup_agent
# from chains.custom_chains import (
#     get_summary_chain,
#     get_interests_chain,
#     get_ice_breaker_chain,
# )
# from third_parties.linkedin import scrape_linkedin_profile
# from third_parties.twitter import scrape_user_tweets, scrape_user_tweets_mock
# from output_parsers import (
#     Summary,
#     IceBreaker,
#     TopicOfInterest,
# )


# def ice_break_with(
#     name: str,
# ) -> Tuple[Summary, TopicOfInterest, IceBreaker, str]:
#     linkedin_username = linkedin_lookup_agent(name=name)
#     linkedin_data = scrape_linkedin_profile(linkedin_profile_url=linkedin_username)

#     twitter_username = twitter_lookup_agent(name=name)
#     tweets = scrape_user_tweets_mock(username=twitter_username)

#     summary_chain = get_summary_chain()
#     summary_and_facts: Summary = summary_chain.invoke(
#         input={"information": linkedin_data, "twitter_posts": tweets},
#     )

#     interests_chain = get_interests_chain()
#     interests: TopicOfInterest = interests_chain.invoke(
#         input={"information": linkedin_data, "twitter_posts": tweets}
#     )

#     ice_breaker_chain = get_ice_breaker_chain()
#     ice_breakers: IceBreaker = ice_breaker_chain.invoke(
#         input={"information": linkedin_data, "twitter_posts": tweets}
#     )

#     return (
#         summary_and_facts,
#         interests,
#         ice_breakers,
#         linkedin_data.get("photoUrl"),
#     )
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from third_parties.linkedin import scrape_linkedin_profile
from agents.linkedin_lookup_agent import lookup as linkedin_lookup_agent

load_dotenv()

information = """
Name: Jason Cacante
Occupation: Software Engineer
Location: San Francisco, CA
Education: B.S. in Computer Science from Stanford University
Skills: Python, JavaScript, React, Node.js
Hobbies: Hiking, Photography, Playing Guitar
LinkedIn: https://www.linkedin.com/in/jasoncacante
Twitter: https://twitter.com/jasoncacante
"""


def ice_break_with(name: str) -> str:
    """Generates a summary and interesting facts about a person."""
    linkedin_url = linkedin_lookup_agent(name=name)
    linkedin_data = scrape_linkedin_profile(
        linkedin_profile_url=linkedin_url, mock=False
    )

    summary_template = """
    given the information {information} about a person I want you to create:
    1. A short summary
    2. Two interesting facts about them
    """
    summary_prompt = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
    )
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.0)
    # llm = ChatOllama(model="llama3")
    chain = summary_prompt | llm | StrOutputParser()
    res = chain.invoke(input={"information": linkedin_data})
    print(res)
    return res


if __name__ == "__main__":
    print("Starting ice breaker...")
    ice_break_with(name="Jason Cacante who works in Agricapital S.A.S")
    print("Ice breaker completed.")
