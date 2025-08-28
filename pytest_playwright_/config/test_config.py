import os
import yaml
from typing import Dict, Any
from dataclasses import dataclass

@dataclass
class TestConfig:
    """Centralized test configuration."""
    
    # Browser settings
    headless: bool = True
    slow_mo: int = 200
    viewport_width: int = 1920
    viewport_height: int = 1080
    
    # Timeouts
    default_timeout: int = 10000
    navigation_timeout: int = 30000
    element_timeout: int = 5000
    
    # Test settings
    max_retries: int = 3
    screenshot_on_failure: bool = True
    video_recording: bool = True
    
    # URLs
    base_url: str = "https://the-internet.herokuapp.com"
    duckduckgo_url: str = "https://duckduckgo.com/"
    wikipedia_url: str = "https://www.wikipedia.org/"
    github_url: str = "https://github.com/"
    
    # Credentials
    username: str = "tomsmith"
    password: str = "SuperSecretPassword!"
    
    # Anti-bot settings
    human_like_delays: bool = True
    random_delays: bool = True
    
    @classmethod
    def from_yaml(cls, file_path: str = "config/config.yaml") -> "TestConfig":
        """Load configuration from YAML file."""
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                data = yaml.safe_load(f)
                return cls(**data)
        return cls()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert config to dictionary."""
        return {
            'headless': self.headless,
            'slow_mo': self.slow_mo,
            'viewport_width': self.viewport_width,
            'viewport_height': self.viewport_height,
            'default_timeout': self.default_timeout,
            'navigation_timeout': self.navigation_timeout,
            'element_timeout': self.element_timeout,
            'max_retries': self.max_retries,
            'screenshot_on_failure': self.screenshot_on_failure,
            'video_recording': self.video_recording,
            'base_url': self.base_url,
            'duckduckgo_url': self.duckduckgo_url,
            'wikipedia_url': self.wikipedia_url,
            'github_url': self.github_url,
            'username': self.username,
            'password': self.password,
            'human_like_delays': self.human_like_delays,
            'random_delays': self.random_delays
        }
