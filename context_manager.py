class ContextManager:
    def __init__(self):
        self.context = {}

    def update(self, key, value):
        self.context[key] = value

    def get(self, key):
        return self.context.get(key, None)

    def show_context(self):
        return self.context
