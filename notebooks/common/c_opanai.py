from anthropic import Anthropic
from types import SimpleNamespace


class Responses:

    def __init__(self, client):
        self.client = client

    def create(self, model, input, max_tokens=4096):

        response = self.client.messages.create(
            model=model,
            max_tokens=max_tokens,
            messages=[
                {"role": "user", "content": input}
            ]
        )

        output_text = "".join(
            block.text
            for block in response.content
            if block.type == "text"
        )

        return SimpleNamespace(
            output_text=output_text
        )


class OpenAI:

    def __init__(self):
        self.client = Anthropic()
        self.responses = Responses(self.client)