import requests

API_URL = "https://api.telegram.org/bot{token}/{method}"
TIMEOUT = 120


class TelegramBot:
    """Minimal Telegram Bot API client (only what this bot needs)."""

    def __init__(self, token):
        self.token = token

    def _call(self, method, data, files=None):
        response = requests.post(API_URL.format(token=self.token, method=method),
                                 data=data, files=files, timeout=TIMEOUT)
        response.raise_for_status()
        return response.json()

    def send_message(self, chat_id, text, disable_web_page_preview=False):
        return self._call("sendMessage", {
            "chat_id": chat_id,
            "text": text,
            "disable_web_page_preview": str(disable_web_page_preview).lower(),
        })

    def send_document(self, chat_id, document, caption=None):
        data = {"chat_id": chat_id}
        if caption:
            data["caption"] = caption
        with open(document, "rb") as f:
            return self._call("sendDocument", data, files={"document": f})
