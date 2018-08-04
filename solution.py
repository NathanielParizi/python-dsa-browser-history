class BrowserHistory:
    """Navigate by index and discard forward history when visiting a new page."""
    def __init__(self, homepage):
        self.pages = [homepage]
        self.index = 0

    def visit(self, url):
        del self.pages[self.index + 1:]
        self.pages.append(url)
        self.index += 1

    def back(self, steps):
        if steps < 0:
            raise ValueError("negative steps")
        self.index = max(0, self.index - steps)
        return self.pages[self.index]

    def forward(self, steps):
        if steps < 0:
            raise ValueError("negative steps")
        self.index = min(len(self.pages) - 1, self.index + steps)
        return self.pages[self.index]
