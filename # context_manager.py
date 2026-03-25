class ContextManager:
    def __init__(self):
        self.context = {}

    def set(self, key, value):
        self.context[key] = value

    def get(self, key):
        return self.context.get(key, None)

    # 🔥 NEW: store webpage data
    def set_web_context(self, url, content):
        self.context["web"] = {
            "url": url,
            "content": content
        }

    def get_web_context(self):
        return self.context.get("web", None)
