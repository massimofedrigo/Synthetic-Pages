import requests
import json
import re
from config import Config


class DeepSeekAPI:
    BASE_URL = "https://openrouter.ai/api/v1/chat/completions"

    def __init__(self):
        self.api_key = Config.OPENROUTER_API_KEY
        print(f"API Key loaded.")  # For debug

        if not self.api_key:
            raise ValueError("API Key non configurata!")

        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "HTTP-Referer": "https://algowiki.org",
            "X-Title": "AlgoWiki",
            "Content-Type": "application/json"
        }

    def generate_content(self, prompt, max_tokens=4000):
        payload = {
            "model": "deepseek/deepseek-r1-0528:free",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.3,
            "max_tokens": max_tokens
        }

        try:
            response = requests.post(
                self.BASE_URL,
                json=payload,
                headers=self.headers,
                timeout=30
            )

            # Check status code
            if response.status_code != 200:
                print(f"Errore API [{response.status_code}]: {response.text}.")
                return ""

            response_data = response.json()

            if "choices" in response_data and len(response_data["choices"]) > 0:
                return response_data["choices"][0]["message"]["content"]
            else:
                print(f"Unexpected answer structure: {response_data}.")
                return ""

        except Exception as e:
            print(f"Exception occured during API call: {str(e)}")
            return ""

    def parse_algorithm(self, response):
        if not response:
            return {}

        try:
            # Rimuove i markdown e spazi superflui
            clean_response = re.sub(r'```json|```', '', response).strip()

            # Gestione di risposte con JSON malformati
            if not clean_response.startswith('{'):
                start = clean_response.find('{')
                if start != -1:
                    clean_response = clean_response[start:]

            return json.loads(clean_response)

        except json.JSONDecodeError:
            print("❌ Errore nel parsing del JSON. Tentativo di riparazione...")
            try:
                # Tentativo di estrarre il JSON
                start = response.find('{')
                end = response.rfind('}') + 1
                json_str = response[start:end]

                # Sostituzioni per correggere errori comuni
                json_str = json_str.replace("'", '"')
                json_str = json_str.replace("True", "true").replace("False", "false")

                return json.loads(json_str)
            except Exception as e:
                print(f"🔥 Riparazione fallita: {str(e)}")
                return {}
        except Exception as e:
            print(f"🔥 Errore imprevisto: {str(e)}")
            return {}
