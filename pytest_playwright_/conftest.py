import pytest
from playwright.sync_api import sync_playwright
import os

@pytest.fixture
def config():
    return {
        "username": "tomsmith",
        "password": "SuperSecretPassword!",
        "base_url": "https://the-internet.herokuapp.com"
    }

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="function")
def page(playwright_instance, request):
    # Launch browser with anti-detection settings
    browser = playwright_instance.chromium.launch(
        headless=True, 
        slow_mo=200,
        args=[
            '--disable-blink-features=AutomationControlled',
            '--disable-dev-shm-usage',
            '--no-sandbox',
            '--disable-setuid-sandbox',
            '--disable-web-security',
            '--disable-features=VizDisplayCompositor'
        ]
    )
    
    # Create context with realistic user agent and viewport
    context = browser.new_context(
        record_video_dir="reports/videos",
        user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        viewport={'width': 1920, 'height': 1080},
        locale='en-US',
        timezone_id='America/New_York'
    )
    
    # Add script to hide automation indicators
    context.add_init_script("""
        Object.defineProperty(navigator, 'webdriver', {
            get: () => undefined,
        });
    """)
    
    page = context.new_page()
    
    yield page  # test runs here

    # --- SAVE SCREENSHOT ALWAYS ---
    test_name = request.node.name.replace("/", "_")
    screenshot_path = f"reports/screenshots/{test_name}.png"
    os.makedirs("reports/screenshots", exist_ok=True)
    try:
        page.screenshot(path=screenshot_path, full_page=True)
    except Exception:
        screenshot_path = None

    # --- SAVE VIDEO ---
    video_path = None
    try:
        video = page.video
        context.close()  # this finalizes the video
        if video:
            video_path = video.path()
    except Exception:
        context.close()
    browser.close()

    # Attach paths to report
    if hasattr(request.node, "rep_call"):
        extra = getattr(request.node.rep_call, "extra", [])
        if screenshot_path and os.path.exists(screenshot_path):
            try:
                if pytest_html and hasattr(pytest_html, 'extras'):
                    extra.append(pytest_html.extras.html(
                        f'<div><a href="{screenshot_path}">Screenshot</a></div>'
                    ))
            except Exception:
                pass
        if video_path and os.path.exists(video_path):
            try:
                if pytest_html and hasattr(pytest_html, 'extras'):
                    extra.append(pytest_html.extras.html(
                        f'<div><a href="{video_path}">Video</a></div>'
                    ))
            except Exception:
                pass
        request.node.rep_call.extra = extra


# ==============================
# pytest-html hooks
# ==============================
def pytest_configure(config):
    global pytest_html
    try:
        pytest_html = config.pluginmanager.getplugin("html")
    except Exception:
        pytest_html = None


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # this makes test result available in fixtures
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
