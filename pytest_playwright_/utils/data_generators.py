def search_queries():
    for q in [
        "Playwright Python",
        "Pytest fixtures best practices",
        "Page Object Model design"
    ]:
        yield q

def todo_items():
    for i in range(1, 4):
        yield f"Task number {i}"

def take(n, iterable):
    out = []
    for i, x in enumerate(iterable):
        if i >= n: break
        out.append(x)
    return out
