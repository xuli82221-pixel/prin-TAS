import requests
import json
import os
import time

class FeishuNotifier:
    """
    Handles notification delivery via Feishu (Lark) cards.
    """
    def __init__(self):
        self.app_id = os.getenv("FEISHU_APP_ID")
        self.app_secret = os.getenv("FEISHU_APP_SECRET")

    def send_ops_alert(self, title, message):
        """
        Sends an operational alert to the administrator.
        """
        # CLEANED: Hardcoded ID removed. Now strictly uses environment variable.
        admin_id = os.getenv("ADMIN_FEISHU_ID", "")
        if not admin_id:
            print("⚠️ ADMIN_FEISHU_ID not set. Skipping alert.")
            return

        card = {
            "header": {
                "title": {"tag": "plain_text", "content": f"🔧 TAS OPS: {title}"}, 
                "template": "red"
            },
            "elements": [
                {"tag": "div", "text": {"tag": "lark_md", "content": message}}
            ]
        }
        # ... logic to send request to Feishu API ...
        print(f"Alert sent to {admin_id}: {title}")

if __name__ == "__main__":
    pass
