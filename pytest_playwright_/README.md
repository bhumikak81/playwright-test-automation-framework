# Playwright Test Automation Framework

A comprehensive test automation framework built with Playwright, Pytest, and Python for web application testing. This framework provides robust testing capabilities with advanced reporting, parallel execution, and performance monitoring.

## Features

- **Cross-browser Testing**: Support for Chromium, Firefox, and WebKit
- **Page Object Model**: Clean and maintainable test structure
- **Parallel Execution**: Run tests in parallel for faster execution
- **Advanced Reporting**: HTML reports with screenshots and videos
- **Performance Monitoring**: Real-time CPU and memory usage tracking
- **Retry Mechanism**: Automatic retry for flaky tests
- **Test Markers**: Organize tests with custom markers
- **Configuration Management**: YAML-based configuration
- **Screenshot & Video Capture**: Automatic capture on test failures

## Project Structure

```
pytest_playwright_full_fixed/
├── config/                 # Configuration files
│   ├── config.yaml        # Main configuration
│   └── test_config.py     # Test configuration loader
├── pages/                 # Page Object Model classes
│   ├── base_page.py       # Base page class
│   ├── duckduckgo_page.py # DuckDuckGo page object
│   ├── google_page.py     # Google page object
│   ├── github_page.py     # GitHub page object
│   ├── login_page.py      # Login page object
│   └── wikipedia_page.py  # Wikipedia page object
├── tests/                 # Test files
│   ├── test_duckduckgo.py # DuckDuckGo search tests
│   ├── test_google_search.py # Google search tests
│   ├── test_github_search.py # GitHub search tests
│   ├── test_login.py      # Login functionality tests
│   ├── test_search_demo.py # Demo site search tests
│   ├── test_todomvc.py    # TodoMVC application tests
│   └── test_wikipedia_search.py # Wikipedia search tests
├── utils/                 # Utility modules
│   ├── data_generators.py # Test data generation
│   ├── decorators.py      # Custom decorators
│   ├── generators.py      # Data generators
│   ├── performance_monitor.py # Performance monitoring
│   ├── retry_utils.py     # Retry utilities
│   └── test_data.py       # Test data management
├── reports/               # Test reports and artifacts
│   ├── screenshots/       # Test screenshots
│   ├── videos/           # Test recordings
│   ├── performance/      # Performance reports
│   └── logs/             # Test logs
├── conftest.py           # Pytest configuration
├── pytest.ini           # Pytest settings
├── requirements.txt      # Python dependencies
└── run_tests.py         # Test runner script
```

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd pytest_playwright_full_fixed
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate

   # macOS/Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers**
   ```bash
   playwright install
   ```

## Quick Start

### Run All Tests
```bash
python run_tests.py
```

### Run Tests in Parallel
```bash
python run_tests.py --parallel --workers 4
```

### Run Specific Test File
```bash
python run_tests.py --pattern tests/test_login.py
```

### Run Tests by Marker
```bash
python run_tests.py --marker smoke
python run_tests.py --marker ui
python run_tests.py --marker search
```

## Test Markers

The framework uses custom markers to categorize tests:

- **smoke**: Fast checks for critical functionality
- **regression**: Broader coverage tests
- **search**: Search functionality tests
- **ui**: User interface tests
- **slow**: Long-running tests

## Configuration

### Main Configuration (`config/config.yaml`)
```yaml
browser:
  headless: true
  slow_mo: 200
  timeout: 30000

test_data:
  base_url: "https://the-internet.herokuapp.com"
  username: "tomsmith"
  password: "SuperSecretPassword!"

reporting:
  screenshots: true
  videos: true
  html_report: true
```

### Pytest Configuration (`pytest.ini`)
```ini
[pytest]
addopts = -q -ra --strict-markers
markers =
    smoke: fast checks
    regression: broader coverage
    search: search flows
    ui: ui tests
    slow: long-running tests
```

## Test Examples

### Page Object Model Example
```python
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.username_input = "#username"
        self.password_input = "#password"
        self.login_button = "#login button"

    def login(self, username, password):
        self.fill(self.username_input, username)
        self.fill(self.password_input, password)
        self.click(self.login_button)
```

### Test Example
```python
import pytest
from pages.login_page import LoginPage

@pytest.mark.smoke
@pytest.mark.ui
def test_valid_login(page):
    login_page = LoginPage(page)
    login_page.goto("https://the-internet.herokuapp.com/login")
    login_page.login("tomsmith", "SuperSecretPassword!")
    
    assert page.url == "https://the-internet.herokuapp.com/secure"
```

## Test Runner Options

The enhanced test runner (`run_tests.py`) provides multiple options:

```bash
# Basic usage
python run_tests.py

# Parallel execution
python run_tests.py --parallel --workers 4

# Run specific test pattern
python run_tests.py --pattern "test_login"

# Run tests by marker
python run_tests.py --marker smoke

# Use custom configuration
python run_tests.py --config custom_config.yaml
```

### Available Options:
- `--parallel, -p`: Run tests in parallel
- `--workers, -w`: Number of parallel workers (default: 2)
- `--pattern`: Run tests matching pattern
- `--marker, -m`: Run tests by marker
- `--config`: Path to configuration file

## Reports and Artifacts

After test execution, the following artifacts are generated:

### HTML Report
- Location: `reports/report.html`
- Features: Interactive test results, screenshots, videos
- Self-contained: Can be shared without dependencies

### Screenshots
- Location: `reports/screenshots/`
- Captured: On test failures and custom points
- Format: PNG files with test names

### Videos
- Location: `reports/videos/`
- Captured: For all test executions
- Format: WebM files

### Performance Reports
- Location: `reports/performance/`
- Data: CPU and memory usage
- Format: JSON files

## Utilities

### Performance Monitoring
```python
from utils.performance_monitor import performance_monitor

# Start monitoring
performance_monitor.start_monitoring("test_suite")

# Get current performance
performance = performance_monitor.get_current_test_performance()
print(f"CPU: {performance.cpu_peak}%, Memory: {performance.memory_peak}%")

# Stop monitoring
performance_monitor.stop_monitoring()
```

### Retry Decorator
```python
from utils.retry_utils import retry_on_failure

@retry_on_failure(max_attempts=3, delay=2)
def flaky_function():
    # Function that might fail occasionally
    pass
```

### Test Data Generation
```python
from utils.generators import search_queries, take

# Generate test data
queries = list(take(5, search_queries()))
```

## Best Practices

### 1. Page Object Model
- Keep page objects in the `pages/` directory
- Inherit from `BasePage` for common functionality
- Use descriptive selectors and method names

### 2. Test Organization
- Use meaningful test names
- Group related tests in the same file
- Use appropriate markers for categorization

### 3. Configuration
- Keep configuration in YAML files
- Use environment variables for sensitive data
- Separate test data from test logic

### 4. Reporting
- Review HTML reports after test runs
- Check screenshots for visual regressions
- Monitor performance trends

## Troubleshooting

### Common Issues

1. **Browser Installation**
   ```bash
   # Reinstall browsers if needed
   playwright install --force
   ```

2. **Permission Issues (Linux/macOS)**
   ```bash
   # Fix browser permissions
   playwright install-deps
   ```

3. **Virtual Environment**
   ```bash
   # Ensure virtual environment is activated
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # macOS/Linux
   ```

4. **Dependencies**
   ```bash
   # Update dependencies
   pip install -r requirements.txt --upgrade
   ```

### Debug Mode
```bash
# Run with debug output
python -m pytest -v -s --tb=long
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Write tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the test examples

## Acknowledgments

- [Playwright](https://playwright.dev/) - Browser automation
- [Pytest](https://pytest.org/) - Testing framework
- [Page Object Model](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/) - Design pattern
