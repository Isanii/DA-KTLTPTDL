#!/usr/bin/env python
"""
Test script to verify web functionality of the Computer Hardware Analytics Platform
This script starts the Flask app, runs tests, and then stops the app.
"""
import requests
import sys
import time
import subprocess
import signal
import os

PORT = 5000
BASE_URL = f"http://127.0.0.1:{PORT}"
FLASK_APP_PATH = "app.py"

def start_flask_app():
    """Start the Flask app as a subprocess."""
    print("Starting Flask app...")
    # On Windows, we use CREATE_NEW_CONSOLE to avoid issues with Ctrl+C
    # But we don't want a new console, so we'll just use PIPE for output
    flask_process = subprocess.Popen(
        [sys.executable, FLASK_APP_PATH],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if os.name == 'nt' else 0
    )
    return flask_process

def wait_for_app_ready(timeout=30):
    """Wait for the Flask app to be ready by checking the home page."""
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            response = requests.get(BASE_URL, timeout=5)
            if response.status_code == 200:
                print("Flask app is ready!")
                return True
        except requests.exceptions.RequestException:
            pass
        time.sleep(1)
    return False

def stop_flask_app(flask_process):
    """Stop the Flask app subprocess."""
    print("Stopping Flask app...")
    if os.name == 'nt':
        # On Windows, we send CTRL_BREAK_EVENT to the process group
        flask_process.send_signal(signal.CTRL_BREAK_EVENT)
    else:
        flask_process.terminate()
    flask_process.wait(timeout=10)
    if flask_process.poll() is None:
        flask_process.kill()
        flask_process.wait()

def test_home_page():
    """Test that the home page loads successfully"""
    print("Testing home page...")
    try:
        response = requests.get(f"{BASE_URL}/", timeout=10)
        if response.status_code == 200:
            print("PASS: Home page loads successfully")
            # Check for key elements
            if "Computer Hardware Analytics Platform" in response.text:
                print("PASS: Home page contains correct title")
            else:
                print("FAIL: Home page missing expected title")
                return False
            if "Trang chủ" in response.text:
                print("PASS: Home page contains Vietnamese text")
            else:
                print("FAIL: Home page missing Vietnamese text")
                return False
            return True
        else:
            print(f"FAIL: Home page failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"ERROR: Error accessing home page: {e}")
        return False

def test_search_functionality():
    """Test search functionality"""
    print("\nTesting search functionality...")
    try:
        # Test search with a term that should exist
        response = requests.get(f"{BASE_URL}/search/?q=GPU", timeout=10)
        if response.status_code == 200:
            print("PASS: Search page loads successfully")
            # Check if we get results
            if "Không tìm thấy sản phẩm" not in response.text or "results" in response.text.lower():
                print("PASS: Search returns results or handles no results gracefully")
            else:
                print("⚠ Search returned no results (might be OK if no products match)")
            return True
        else:
            print(f"FAIL: Search failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"FAIL: Error testing search: {e}")
        return False

def test_product_routes():
    """Test product-related routes"""
    print("\nTesting product routes...")
    try:
        # Test products page
        response = requests.get(f"{BASE_URL}/products/", timeout=10)
        if response.status_code == 200:
            print("PASS: Products page loads successfully")
        else:
            print(f"FAIL: Products page failed with status {response.status_code}")
            return False

        # Test search suggestions API
        response = requests.get(f"{BASE_URL}/search-suggestions?q=ASUS", timeout=10)
        if response.status_code == 200:
            print("PASS: Search suggestions API works")
        else:
            print(f"FAIL: Search suggestions API failed with status {response.status_code}")
            return False

        return True
    except Exception as e:
        print(f"FAIL: Error testing product routes: {e}")
        return False

def test_compare_functionality():
    """Test compare functionality"""
    print("\nTesting compare functionality...")
    try:
        # Test compare index page
        response = requests.get(f"{BASE_URL}/compare/", timeout=10)
        if response.status_code == 200:
            print("PASS: Compare page loads successfully")
        else:
            print(f"FAIL: Compare page failed with status {response.status_code}")
            return False

        return True
    except Exception as e:
        print(f"FAIL: Error testing compare functionality: {e}")
        return False

def test_analytics_functionality():
    """Test analytics functionality"""
    print("\nTesting analytics functionality...")
    try:
        # Test analytics index page
        response = requests.get(f"{BASE_URL}/analytics/", timeout=10)
        if response.status_code == 200:
            print("PASS: Analytics page loads successfully")
        else:
            print(f"FAIL: Analytics page failed with status {response.status_code}")
            return False

        # Test API stats endpoint
        response = requests.get(f"{BASE_URL}/analytics/api/stats", timeout=10)
        if response.status_code == 200:
            print("PASS: Analytics API stats endpoint works")
        else:
            print(f"FAIL: Analytics API stats failed with status {response.status_code}")
            return False

        return True
    except Exception as e:
        print(f"FAIL: Error testing analytics functionality: {e}")
        return False

def test_product_detail_page():
    """Test that the product detail page loads without error (either 200 or 404 is acceptable, but not 500)"""
    print("\nTesting product detail page...")
    try:
        # We'll try with product_id=1, but if that doesn't exist we might get 404.
        response = requests.get(f"{BASE_URL}/products/1", timeout=10)
        if response.status_code == 200:
            print("PASS: Product detail page loads successfully (status 200)")
            # Check for key elements
            if "Computer Hardware Analytics Platform" in response.text:
                print("PASS: Product detail page contains correct title")
            else:
                print("FAIL: Product detail page missing expected title")
                return False
            return True
        elif response.status_code == 404:
            print("PASS: Product detail page returns 404 (product not found, which is acceptable)")
            return True
        else:
            print(f"FAIL: Product detail page failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"ERROR: Error accessing product detail page: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("Computer Hardware Analytics Platform - Web Test")
    print("=" * 60)

    # Check if we should skip starting the Flask app (useful when app is already running)
    skip_start = os.environ.get('SKIP_START_FLASK', '').lower() in ('1', 'true', 'yes')
    flask_process = None
    try:
        if not skip_start:
            # Start the Flask app
            flask_process = start_flask_app()

            # Wait for the app to be ready
            if not wait_for_app_ready():
                print("FAIL: Flask app did not become ready in time")
                # Try to get the output from the Flask app for debugging
                stdout, stderr = flask_process.communicate(timeout=5)
                print("Flask app stdout:", stdout.decode())
                print("Flask app stderr:", stderr.decode())
                return 1
        else:
            print("Skipping Flask app startup (using existing instance)")

        tests = [
            test_home_page,
            test_search_functionality,
            test_product_routes,
            test_compare_functionality,
            test_analytics_functionality,
            test_product_detail_page
        ]

        passed = 0
        total = len(tests)

        for test in tests:
            if test():
                passed += 1

        print("\n" + "=" * 60)
        print(f"Test Results: {passed}/{total} tests passed")

        if passed == total:
            print("ALL TESTS PASSED!")
            return 0
        else:
            print("SOME TESTS FAILED.")
            return 1

    except Exception as e:
        print(f"FAIL: Unexpected error during testing: {e}")
        return 1
    finally:
        # Ensure the Flask app is stopped only if we started it
        if flask_process and not skip_start:
            stop_flask_app(flask_process)

if __name__ == "__main__":
    sys.exit(main())