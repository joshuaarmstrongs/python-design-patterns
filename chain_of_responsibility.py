class Handler:
    def __init__(self, next_handler=None):
        self.next = next_handler
    def handle(self, req):
        if self.next: return self.next.handle(req)
        return None
