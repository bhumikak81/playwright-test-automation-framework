import functools
import time
import traceback

def measure_time(func):
    """Measure execution time of a function."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"[measure_time] {func.__name__} took {(end - start)*1000:.1f} ms")
        return result
    return wrapper


def retry(times=3, exceptions=(Exception,), delay=1):
    """Retry a function if exceptions occur."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    print(f"[retry] {func.__name__} failed ({e}), attempt {attempt+1}/{times}")
                    if attempt < times - 1:
                        time.sleep(delay)
            raise
        return wrapper
    return decorator


def screenshot_on_fail(func):
    """
    Pytest-style decorator: if a test fails, take a screenshot (if page object exists).
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        page = None
        # try to find a Playwright page object in args/kwargs
        for arg in list(args) + list(kwargs.values()):
            try:
                if hasattr(arg, "screenshot"):
                    page = arg
                    break
                if hasattr(arg, "page") and hasattr(arg.page, "screenshot"):
                    page = arg.page
                    break
            except Exception:
                pass

        try:
            return func(*args, **kwargs)
        except Exception as e:
            if page:
                try:
                    screenshot_path = f"screenshots/{func.__name__}.png"
                    page.screenshot(path=screenshot_path, full_page=True)
                    print(f"[screenshot_on_fail] Saved screenshot to {screenshot_path}")
                except Exception as inner:
                    print(f"[screenshot_on_fail] Could not take screenshot: {inner}")
            print("[screenshot_on_fail] Exception traceback:")
            traceback.print_exc()
            raise e
    return wrapper
