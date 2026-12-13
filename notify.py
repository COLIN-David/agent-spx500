"""Envoi des alertes ntfy. Le sujet et le code de contrôle viennent des Secrets GitHub."""
import os

import requests


def send(title: str, message: str, priority: str = "high") -> bool:
    topic = os.environ.get("NTFY_TOPIC")
    if not topic:
        print("NTFY_TOPIC absent : alerte non envoyée\n" + message)
        return False
    code = os.environ.get("CONTROL_CODE", "")
    if code:
        message += f"\n\nCode de contrôle : {code}"
    r = requests.post(f"https://ntfy.sh/{topic}", data=message.encode("utf-8"),
                      headers={"Title": title, "Priority": priority,
                               "Tags": "chart_with_upwards_trend"}, timeout=15)
    return r.ok
