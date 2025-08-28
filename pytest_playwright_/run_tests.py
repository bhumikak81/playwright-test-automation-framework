
import subprocess
import sys
import os
import argparse
import time
from datetime import datetime
from utils.performance_monitor import performance_monitor
from utils.test_data import TestDataManager
from config.test_config import TestConfig

def setup_directories():
    """Create necessary directories."""
    directories = [
        "reports",
        "reports/screenshots", 
        "reports/videos",
        "reports/performance",
        "reports/logs"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

def run_tests_parallel(workers: int = 2):
    """Run tests in parallel using pytest-xdist."""
    cmd = [
        sys.executable, "-m", "pytest",
        "-n", str(workers),  # Number of workers
        "--dist=loadfile",   # Distribute by file
        "--html=reports/report.html",
        "--self-contained-html",
        "--metadata", "Platform", "Windows",
        "--metadata", "Browser", "Chromium",
        "--metadata", "Framework", "Playwright",
        "--reruns", "1",  # Retry failed tests once
        "--reruns-delay", "2",  # Wait 2 seconds between retries
        "-v"
    ]
    
    return subprocess.run(cmd)

def run_tests_sequential():
    """Run tests sequentially."""
    cmd = [
        sys.executable, "-m", "pytest",
        "--html=reports/report.html",
        "--self-contained-html",
        "--metadata", "Platform", "Windows",
        "--metadata", "Browser", "Chromium", 
        "--metadata", "Framework", "Playwright",
        "--reruns", "1",
        "--reruns-delay", "2",
        "-v"
    ]
    
    return subprocess.run(cmd)

def run_specific_tests(test_pattern: str):
    """Run specific tests matching a pattern."""
    cmd = [
        sys.executable, "-m", "pytest",
        test_pattern,
        "--html=reports/report.html",
        "--self-contained-html",
        "-v"
    ]
    
    return subprocess.run(cmd)

def run_tests_by_marker(marker: str):
    """Run tests by marker (e.g., smoke, ui, search)."""
    cmd = [
        sys.executable, "-m", "pytest",
        "-m", marker,
        "--html=reports/report.html",
        "--self-contained-html",
        "-v"
    ]
    
    return subprocess.run(cmd)

def generate_test_report():
    """Generate comprehensive test report."""
    test_data = TestDataManager()
    stats = test_data.get_test_statistics()
    
    report = f"""
=== Test Execution Report ===
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Test Statistics:
- Total Tests: {stats['total']}
- Passed: {stats['passed']}
- Failed: {stats['failed']}
- Skipped: {stats['skipped']}
- Success Rate: {stats['success_rate']:.1f}%

Performance Summary:
- Peak CPU Usage: {performance_monitor.get_current_test_performance().cpu_peak if performance_monitor.get_current_test_performance() else 'N/A'}%
- Peak Memory Usage: {performance_monitor.get_current_test_performance().memory_peak if performance_monitor.get_current_test_performance() else 'N/A'}%

Reports Generated:
- HTML Report: reports/report.html
- Screenshots: reports/screenshots/
- Videos: reports/videos/
- Performance: reports/performance/
"""
    
    with open("reports/test_summary.txt", "w") as f:
        f.write(report)
    
    print(report)

def main():
    parser = argparse.ArgumentParser(description="Enhanced Test Runner")
    parser.add_argument("--parallel", "-p", action="store_true", 
                       help="Run tests in parallel")
    parser.add_argument("--workers", "-w", type=int, default=2,
                       help="Number of parallel workers (default: 2)")
    parser.add_argument("--pattern", type=str,
                       help="Run tests matching pattern (e.g., test_login)")
    parser.add_argument("--marker", "-m", type=str,
                       help="Run tests by marker (e.g., smoke, ui, search)")
    parser.add_argument("--config", type=str, default="config/config.yaml",
                       help="Path to configuration file")
    
    args = parser.parse_args()
    
    # Setup
    print("Starting Enhanced Test Runner...")
    setup_directories()
    
    # Load configuration
    config = TestConfig.from_yaml(args.config)
    print(f"Loaded configuration from: {args.config}")
    
    # Start performance monitoring
    performance_monitor.start_monitoring("test_suite")
    
    start_time = time.time()
    
    try:
        # Run tests based on arguments
        if args.pattern:
            print(f"Running tests matching pattern: {args.pattern}")
            result = run_specific_tests(args.pattern)
        elif args.marker:
            print(f"Running tests with marker: {args.marker}")
            result = run_tests_by_marker(args.marker)
        elif args.parallel:
            print(f"Running tests in parallel with {args.workers} workers")
            result = run_tests_parallel(args.workers)
        else:
            print("Running tests sequentially")
            result = run_tests_sequential()
        
        # Stop performance monitoring
        performance_monitor.stop_monitoring()
        
        # Generate reports
        generate_test_report()
        performance_monitor.save_performance_report("reports/performance/performance_report.json")
        performance_monitor.print_performance_summary()
        
        # Print summary
        duration = time.time() - start_time
        print(f"\nTotal execution time: {duration:.2f} seconds")
        
        if result.returncode == 0:
            print("All tests completed successfully!")
        else:
            print("Some tests failed. Check the report for details.")
        
        return result.returncode
        
    except KeyboardInterrupt:
        print("\nTest execution interrupted by user")
        performance_monitor.stop_monitoring()
        return 1
    except Exception as e:
        print(f"Error during test execution: {e}")
        performance_monitor.stop_monitoring()
        return 1

if __name__ == "__main__":
    sys.exit(main())
