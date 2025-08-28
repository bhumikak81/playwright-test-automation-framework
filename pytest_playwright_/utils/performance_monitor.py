import time
import psutil
import threading
from typing import Dict, List, Any
from dataclasses import dataclass, field
from datetime import datetime
import json

@dataclass
class PerformanceMetrics:
    """Performance metrics data structure."""
    timestamp: datetime
    cpu_percent: float
    memory_percent: float
    memory_used_mb: float
    disk_io_read: float
    disk_io_write: float
    network_io_sent: float
    network_io_recv: float

@dataclass
class TestPerformance:
    """Test performance data structure."""
    test_name: str
    start_time: datetime
    end_time: datetime = None
    duration: float = 0.0
    memory_peak: float = 0.0
    cpu_peak: float = 0.0
    metrics: List[PerformanceMetrics] = field(default_factory=list)

class PerformanceMonitor:
    """Monitor system performance during test execution."""
    
    def __init__(self, interval: float = 1.0):
        self.interval = interval
        self.monitoring = False
        self.monitor_thread = None
        self.current_test = None
        self.metrics_history: List[PerformanceMetrics] = []
        
    def start_monitoring(self, test_name: str):
        """Start performance monitoring for a test."""
        self.current_test = TestPerformance(
            test_name=test_name,
            start_time=datetime.now()
        )
        self.monitoring = True
        self.monitor_thread = threading.Thread(target=self._monitor_loop)
        self.monitor_thread.daemon = True
        self.monitor_thread.start()
        
    def stop_monitoring(self):
        """Stop performance monitoring."""
        self.monitoring = False
        if self.current_test:
            self.current_test.end_time = datetime.now()
            self.current_test.duration = (
                self.current_test.end_time - self.current_test.start_time
            ).total_seconds()
            self.current_test.metrics = self.metrics_history.copy()
            
    def _monitor_loop(self):
        """Main monitoring loop."""
        while self.monitoring:
            try:
                metrics = self._collect_metrics()
                self.metrics_history.append(metrics)
                
                # Update peak values
                if self.current_test:
                    self.current_test.memory_peak = max(
                        self.current_test.memory_peak, 
                        metrics.memory_percent
                    )
                    self.current_test.cpu_peak = max(
                        self.current_test.cpu_peak, 
                        metrics.cpu_percent
                    )
                    
                time.sleep(self.interval)
            except Exception as e:
                print(f"Performance monitoring error: {e}")
                break
                
    def _collect_metrics(self) -> PerformanceMetrics:
        """Collect current system metrics."""
        cpu_percent = psutil.cpu_percent(interval=0.1)
        memory = psutil.virtual_memory()
        disk_io = psutil.disk_io_counters()
        network_io = psutil.net_io_counters()
        
        return PerformanceMetrics(
            timestamp=datetime.now(),
            cpu_percent=cpu_percent,
            memory_percent=memory.percent,
            memory_used_mb=memory.used / (1024 * 1024),
            disk_io_read=disk_io.read_bytes if disk_io else 0,
            disk_io_write=disk_io.write_bytes if disk_io else 0,
            network_io_sent=network_io.bytes_sent if network_io else 0,
            network_io_recv=network_io.bytes_recv if network_io else 0
        )
        
    def get_current_test_performance(self) -> TestPerformance:
        """Get performance data for current test."""
        return self.current_test
        
    def save_performance_report(self, filename: str = "performance_report.json"):
        """Save performance report to file."""
        if self.current_test:
            report = {
                'test_name': self.current_test.test_name,
                'start_time': self.current_test.start_time.isoformat(),
                'end_time': self.current_test.end_time.isoformat() if self.current_test.end_time else None,
                'duration': self.current_test.duration,
                'memory_peak': self.current_test.memory_peak,
                'cpu_peak': self.current_test.cpu_peak,
                'metrics_count': len(self.current_test.metrics),
                'average_cpu': sum(m.cpu_percent for m in self.current_test.metrics) / len(self.current_test.metrics) if self.current_test.metrics else 0,
                'average_memory': sum(m.memory_percent for m in self.current_test.metrics) / len(self.current_test.metrics) if self.current_test.metrics else 0
            }
            
            with open(filename, 'w') as f:
                json.dump(report, f, indent=2, default=str)
                
    def print_performance_summary(self):
        """Print performance summary to console."""
        if self.current_test:
            print(f"\n=== Performance Summary for {self.current_test.test_name} ===")
            print(f"Duration: {self.current_test.duration:.2f} seconds")
            print(f"Peak CPU Usage: {self.current_test.cpu_peak:.1f}%")
            print(f"Peak Memory Usage: {self.current_test.memory_peak:.1f}%")
            print(f"Memory Used: {self.current_test.metrics[-1].memory_used_mb:.1f} MB" if self.current_test.metrics else "N/A")

# Global performance monitor instance
performance_monitor = PerformanceMonitor()
