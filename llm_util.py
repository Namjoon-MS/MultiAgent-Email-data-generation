from msal import PublicClientApplication
import json
import requests

class LLMClient:
    _ENDPOINT = 'https://fe-26.qas.bing.net/sdf/chat/completions'
    _SCOPES = ['https://substrate.office.com/llmapi/LLMAPI.dev']

    def __init__(self):
        self._app = PublicClientApplication(
            client_id='68df66a4-cad9-4bfd-872b-c6ddde00d6b2',
            authority='https://login.microsoftonline.com/72f988bf-86f1-41af-91ab-2d7cd011db47',
            enable_broker_on_windows=True
        )

    def _get_token(self):
        accounts = self._app.get_accounts()
        result = None

        if accounts:
            chosen = accounts[0]
            result = self._app.acquire_token_silent(LLMClient._SCOPES, account=chosen)

        if not result:
            # result = self._app.acquire_token_interactive(scopes=LLMClient._SCOPES)
            result = self._app.acquire_token_interactive(
                scopes=LLMClient._SCOPES,
                parent_window_handle=PublicClientApplication.CONSOLE_WINDOW_HANDLE
            )

        if 'error' in result:
            raise ValueError(f"Failed to acquire token. Error: {json.dumps(result, indent=4)}")

        return result["access_token"]

    def send_request(self, model_name, request, max_retries=5, base_delay=10):
        """
        Sends a request to the LLM endpoint with retry logic and exponential backoff for throttling or transient errors.
        """
        token = self._get_token()
        headers = {
            'Content-Type': 'application/json',
            'Authorization': 'Bearer ' + token,
            'X-ModelType': model_name
        }
        body = json.dumps(request).encode('utf-8')
        for attempt in range(max_retries):
            response = requests.post(LLMClient._ENDPOINT, data=body, headers=headers)
            if response.status_code == 200:
                return response.json()
            # Retry on 429 (Too Many Requests) or 5xx errors
            if response.status_code in [429, 500, 502, 503, 504]:
                wait_time = base_delay * (2 ** attempt)
                print(f"Request failed with status {response.status_code}. Retrying in {wait_time} seconds...")
                import time
                time.sleep(wait_time)
            else:
                raise Exception(f"Request failed with status code {response.status_code}. Response: {response.text}")
        raise Exception(f"Request failed after {max_retries} retries. Last response: {response.text}")

'''
# Example usage
llm_client = LLMClient()
content = "Hello. Explain the wormhole to me like I'm 5."
# model_name = "dev-gpt-4o-gg"
model_name = "dev-gpt-5-reasoning"

request_data = {
    "messages": [{"role": "user", "content": content}],
    "max_completion_tokens": 4096
    "logprobs": True,
    "top_logprobs": 5
}
response = llm_client.send_request(model_name, request_data)
response_content = response['choices'][0]['message']['content']
print(response_content)
'''