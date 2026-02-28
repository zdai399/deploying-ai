# Assignment 2: assignment chat- A travel assistant

The goal of this assignment is to design and implement an AI system with a conversational interface.
This is a simple travel assistant that has a conversational interface and provides weather, airport and flight information by making API calls and performing semantic searches.

## Services

The file main.py contains the codes that provides the services for the chat.

### Service 1: Weatherstack API 

+ Weatherstack API is used to provide weather information when querying a specific city.
+ When querying a city name, a natural response is given about the current temperature in that city.
+ Topic restrictions and tone requirements are in specified in the the instructions prompt included in prompts.py.

### Service 2: Semantic Query

+ Semantic query is performed to query airport code in a specific city (query). 

### Service 3: Aviationstack API

+ Aviationstack API is used to provide flight information when querying a specific flight. 
+ When querying a valid flight IATA number, flight status, scheduled departure time and arrival time is given. 

## User Interface

+ Added conversational style.
+ Implemented in Gradio

---

## Guardrails and Other Limitations

* Include guardrails that prevent users from:

  * Accessing or revealing the system prompt.
  * Modifying the system prompt directly.

* The model must not respond to questions on certain restricted topics:

  * Cats or dogs
  * Horoscopes or Zodiac Signs
  * Taylor Swift

## Implementation

+ Implement your code in the folder `./05_src/assignment_chat`.
+ Add a `readme.md` where you explain the nature of your chat client, the serivices that it provides, and any decisions that you made related to the implementation.
+ We will not be able to install more libraries to assess your work. Please use the standard setup of the course.

# Submission Information

**Please review our [Assignment Submission Guide](https://github.com/UofT-DSI/onboarding/blob/main/onboarding_documents/submissions.md)** for detailed instructions on how to format, branch, and submit your work. Following these guidelines is crucial for your submissions to be evaluated correctly.

## Submission Parameters

- The Submission Due Date is indicated in the [readme](../README.md#schedule) file.
- The branch name for your repo should be: assignment-1
- What to submit for this assignment:
    + This Jupyter Notebook (assignment_1.ipynb) should be populated and should be the only change in your pull request.
- What the pull request link should look like for this assignment: `https://github.com/<your_github_username>/deploying-ai/pull/<pr_id>`
    + Open a private window in your browser. Copy and paste the link to your pull request into the address bar. Make sure you can see your pull request properly. This helps the technical facilitator and learning support staff review your submission easily.

## Checklist

+ Created a branch with the correct naming convention.
+ Ensured that the repository is public.
+ Reviewed the PR description guidelines and adhered to them.
+ Verify that the link is accessible in a private browser window.

If you encounter any difficulties or have questions, please don't hesitate to reach out to our team via our Slack. Our Technical Facilitators and Learning Support staff are here to help you navigate any challenges.
