import json
import random
import string
from typing import Dict, List, Any
from dataclasses import dataclass
from datetime import datetime, timedelta

@dataclass
class TestUser:
    """Test user data structure."""
    username: str
    password: str
    email: str
    first_name: str
    last_name: str

class TestDataGenerator:
    """Generate test data for automation."""
    
    @staticmethod
    def random_string(length: int = 8) -> str:
        """Generate random string."""
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    
    @staticmethod
    def random_email() -> str:
        """Generate random email."""
        domains = ['gmail.com', 'yahoo.com', 'hotmail.com', 'test.com']
        username = TestDataGenerator.random_string(8).lower()
        domain = random.choice(domains)
        return f"{username}@{domain}"
    
    @staticmethod
    def random_name() -> str:
        """Generate random name."""
        names = ['John', 'Jane', 'Mike', 'Sarah', 'David', 'Lisa', 'Tom', 'Emma']
        return random.choice(names)
    
    @staticmethod
    def create_test_user() -> TestUser:
        """Create a test user with random data."""
        first_name = TestDataGenerator.random_name()
        last_name = TestDataGenerator.random_string(6).capitalize()
        username = f"{first_name.lower()}_{last_name.lower()}"
        email = TestDataGenerator.random_email()
        password = TestDataGenerator.random_string(10)
        
        return TestUser(
            username=username,
            password=password,
            email=email,
            first_name=first_name,
            last_name=last_name
        )

class TestDataManager:
    """Manage test data and test results."""
    
    def __init__(self, data_file: str = "test_data.json"):
        self.data_file = data_file
        self.test_data = self._load_data()
    
    def _load_data(self) -> Dict[str, Any]:
        """Load test data from file."""
        try:
            with open(self.data_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {
                'users': [],
                'test_results': [],
                'search_queries': [
                    "Playwright Python",
                    "Pytest fixtures best practices", 
                    "Page Object Model design",
                    "Selenium WebDriver",
                    "Test automation framework"
                ]
            }
    
    def _save_data(self):
        """Save test data to file."""
        with open(self.data_file, 'w') as f:
            json.dump(self.test_data, f, indent=2)
    
    def add_test_user(self, user: TestUser):
        """Add a test user to the data store."""
        self.test_data['users'].append({
            'username': user.username,
            'password': user.password,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'created_at': datetime.now().isoformat()
        })
        self._save_data()
    
    def get_test_user(self, index: int = 0) -> TestUser:
        """Get a test user by index."""
        if index < len(self.test_data['users']):
            user_data = self.test_data['users'][index]
            return TestUser(**user_data)
        return TestDataGenerator.create_test_user()
    
    def add_test_result(self, test_name: str, status: str, duration: float, 
                       screenshot_path: str = None, error_message: str = None):
        """Add test result to the data store."""
        result = {
            'test_name': test_name,
            'status': status,
            'duration': duration,
            'timestamp': datetime.now().isoformat(),
            'screenshot_path': screenshot_path,
            'error_message': error_message
        }
        self.test_data['test_results'].append(result)
        self._save_data()
    
    def get_search_queries(self) -> List[str]:
        """Get list of search queries."""
        return self.test_data.get('search_queries', [])
    
    def add_search_query(self, query: str):
        """Add a new search query."""
        if query not in self.test_data['search_queries']:
            self.test_data['search_queries'].append(query)
            self._save_data()
    
    def get_test_statistics(self) -> Dict[str, Any]:
        """Get test execution statistics."""
        results = self.test_data.get('test_results', [])
        if not results:
            return {'total': 0, 'passed': 0, 'failed': 0, 'skipped': 0}
        
        total = len(results)
        passed = len([r for r in results if r['status'] == 'passed'])
        failed = len([r for r in results if r['status'] == 'failed'])
        skipped = len([r for r in results if r['status'] == 'skipped'])
        
        return {
            'total': total,
            'passed': passed,
            'failed': failed,
            'skipped': skipped,
            'success_rate': (passed / total) * 100 if total > 0 else 0
        }
