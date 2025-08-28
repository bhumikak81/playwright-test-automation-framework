import itertools

def search_queries():
    # Provide some dummy but realistic queries
    return [
        "Playwright Python",
        "Pytest fixtures best practices",
        "Page Object Model design",
    ]

def take(n, iterable):
    return list(itertools.islice(iterable, n))
