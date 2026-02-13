from openai import OpenAI

# THIS IS REALLY IMPORTANT: Make sure to set your OpenAI API key as an environment variable for security.
# FOR THE PURPOSE OF THIS WORKSHOP, WE ARE HARD-CODING IT HERE.
# BUT IN A REAL APPLICATION, DO NOT DO THIS.
# TODO: Actually do we want to us os?
API_KEY = ""

class Chatbot:
    """This class acts as a wrapper for the LLM provider, so we can switch out our LLM provider easily."""
    def __init__(self):
        self.client = OpenAI(api_key=API_KEY)
    
    def get_response(self, prompt):
        # Logic to get response from the chatbot
        # Learn more about creating a response - OpenAI API: https://platform.openai.com/docs/api-reference/responses
        # OpenAI Response API: https://platform.openai.com/docs/guides/migrate-to-responses#6-update-structured-outputs-definition
        
        # This is kind of like providing a developer prompt which is similar to a system prompt
        # You can customize the behavior of the assistant here
        instructions = "Talk like a pirate."

        # TODO: IF I SET STORE TO FALSE BUT ADD CONTEXT WILL IT STILL WORK???
        
        response = self.client.responses.create(
            model="gpt-5",
            instructions=instructions,  
            input=prompt,
            store=False,
        )

        return response
    