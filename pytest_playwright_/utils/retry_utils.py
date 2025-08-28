import time
import random
from functools import wraps
from typing import Callable, Any, Optional
from playwright.sync_api import Page, expect

def smart_retry(max_attempts: int = 3, delay: float = 1.0, backoff: float = 2.0):
    """
    Smart retry decorator with exponential backoff and intelligent error handling.
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None
            
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    
                    # Don't retry on certain types of errors
                    if "not found" in str(e).lower() or "timeout" in str(e).lower():
                        break
                    
                    if attempt < max_attempts - 1:
                        sleep_time = delay * (backoff ** attempt) + random.uniform(0, 0.5)
                        time.sleep(sleep_time)
                        
            raise last_exception
        return wrapper
    return decorator

def wait_for_element_with_retry(page: Page, selector: str, timeout: int = 10000, 
                               max_attempts: int = 3) -> Optional[Any]:
    """
    Wait for an element with intelligent retry logic.
    """
    for attempt in range(max_attempts):
        try:
            element = page.locator(selector).first
            expect(element).to_be_visible(timeout=timeout // max_attempts)
            return element
        except Exception as e:
            if attempt == max_attempts - 1:
                raise e
            time.sleep(1)
    return None

def human_like_delay(min_delay: float = 0.5, max_delay: float = 2.0):
    """
    Add human-like random delays to make automation less detectable.
    """
    time.sleep(random.uniform(min_delay, max_delay))

def type_like_human(page: Page, selector: str, text: str, 
                   min_delay: float = 0.05, max_delay: float = 0.15):
    """
    Type text with human-like timing and delays.
    """
    element = page.locator(selector).first
    element.clear()
    
    for char in text:
        element.type(char, delay=random.uniform(min_delay * 1000, max_delay * 1000))
        time.sleep(random.uniform(0.01, 0.03))
