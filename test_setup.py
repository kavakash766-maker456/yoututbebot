#!/usr/bin/env python3
"""
Test suite for Instagram to YouTube Bot
Run tests before deploying the bot
"""

import os
import sys
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BotTests:
    """Test suite for the bot"""
    
    @staticmethod
    def test_dependencies():
        """Test if all required dependencies are installed"""
        print("\n" + "="*50)
        print("Testing Dependencies...")
        print("="*50)
        
        dependencies = [
            ('instaloader', 'Instagram download'),
            ('googleapiclient', 'YouTube API'),
            ('google_auth_oauthlib', 'YouTube authentication'),
            ('schedule', 'Task scheduling'),
            ('dotenv', 'Environment variables'),
            ('requests', 'HTTP requests'),
        ]
        
        all_ok = True
        for module, description in dependencies:
            try:
                __import__(module)
                print(f"✓ {module:20} ({description})")
            except ImportError:
                print(f"✗ {module:20} ({description}) - NOT INSTALLED")
                all_ok = False
        
        return all_ok

    @staticmethod
    def test_youtube_credentials():
        """Test YouTube API credentials"""
        print("\n" + "="*50)
        print("Testing YouTube Credentials...")
        print("="*50)
        
        if not os.path.exists('client_secret.json'):
            print("✗ client_secret.json not found")
            print("  Download from Google Cloud Console and place in this directory")
            return False
        
        print("✓ client_secret.json found")
        
        # Try to parse the JSON
        try:
            import json
            with open('client_secret.json', 'r') as f:
                data = json.load(f)
                if 'installed' in data or 'web' in data:
                    print("✓ client_secret.json has valid structure")
                    return True
                else:
                    print("✗ client_secret.json missing expected keys")
                    return False
        except json.JSONDecodeError:
            print("✗ client_secret.json is not valid JSON")
            return False
        except Exception as e:
            print(f"✗ Error reading client_secret.json: {str(e)}")
            return False

    @staticmethod
    def test_instagram_username():
        """Test Instagram username configuration"""
        print("\n" + "="*50)
        print("Testing Instagram Configuration...")
        print("="*50)
        
        # Check environment variable
        username = os.getenv('INSTAGRAM_USERNAME')
        if username and username != 'target_username':
            print(f"✓ INSTAGRAM_USERNAME is set: {username}")
            return True
        
        # Check bot.py
        try:
            with open('bot.py', 'r') as f:
                content = f.read()
                if "INSTAGRAM_USERNAME = '" in content:
                    # Extract the username
                    import re
                    match = re.search(r"INSTAGRAM_USERNAME = '([^']+)'", content)
                    if match:
                        username = match.group(1)
                        if username != 'target_username':
                            print(f"✓ INSTAGRAM_USERNAME hardcoded in bot.py: {username}")
                            return True
        except Exception as e:
            print(f"Note: Could not read bot.py: {str(e)}")
        
        print("✗ INSTAGRAM_USERNAME not configured")
        print("  Set environment variable: set INSTAGRAM_USERNAME=your_username")
        print("  Or edit bot.py and set INSTAGRAM_USERNAME = 'your_username'")
        return False

    @staticmethod
    def test_file_permissions():
        """Test if we can write files"""
        print("\n" + "="*50)
        print("Testing File Permissions...")
        print("="*50)
        
        try:
            # Test write permission
            test_file = '__test_permissions__.tmp'
            with open(test_file, 'w') as f:
                f.write('test')
            
            # Test read permission
            with open(test_file, 'r') as f:
                content = f.read()
            
            # Clean up
            os.remove(test_file)
            
            print("✓ Can read/write files in current directory")
            return True
        except Exception as e:
            print(f"✗ File permission error: {str(e)}")
            return False

    @staticmethod
    def test_disk_space():
        """Test available disk space"""
        print("\n" + "="*50)
        print("Testing Disk Space...")
        print("="*50)
        
        try:
            import shutil
            stat = shutil.disk_usage('.')
            available_gb = stat.free / (1024**3)
            
            if available_gb >= 2:
                print(f"✓ Available disk space: {available_gb:.1f} GB")
                return True
            else:
                print(f"✗ Low disk space: {available_gb:.1f} GB (need at least 2 GB)")
                return False
        except Exception as e:
            print(f"Note: Could not check disk space: {str(e)}")
            return True  # Don't fail, just warn

    @staticmethod
    def test_internet_connection():
        """Test internet connection"""
        print("\n" + "="*50)
        print("Testing Internet Connection...")
        print("="*50)
        
        try:
            import requests
            timeout = 5
            
            # Test connection to Instagram
            try:
                requests.head('https://www.instagram.com', timeout=timeout)
                print("✓ Can connect to Instagram")
            except:
                print("✗ Cannot connect to Instagram")
                return False
            
            # Test connection to Google APIs
            try:
                requests.head('https://googleapis.com', timeout=timeout)
                print("✓ Can connect to Google APIs")
            except:
                print("✗ Cannot connect to Google APIs")
                return False
            
            return True
        except Exception as e:
            print(f"Note: Could not test internet connection: {str(e)}")
            return True

    @staticmethod
    def test_instagram_connection():
        """Test if target Instagram account is public"""
        print("\n" + "="*50)
        print("Testing Instagram Account...")
        print("="*50)
        
        username = os.getenv('INSTAGRAM_USERNAME') or 'instagram'
        
        try:
            import instaloader
            loader = instaloader.Instaloader()
            profile = instaloader.Profile.from_username(loader.context, username)
            
            if profile.is_private:
                print(f"✗ Account @{username} is PRIVATE")
                print("  Target account must be public!")
                return False
            else:
                print(f"✓ Account @{username} is PUBLIC")
                print(f"  Posts: {profile.mediacount}")
                print(f"  Followers: {profile.followers}")
                return True
        except Exception as e:
            print(f"✗ Error connecting to Instagram: {str(e)}")
            print("  Make sure the username is correct and the account is public")
            return False

    @classmethod
    def run_all_tests(cls):
        """Run all tests"""
        print("\n\n")
        print("╔" + "="*48 + "╗")
        print("║" + " "*10 + "Instagram to YouTube Bot - Test Suite" + " "*1 + "║")
        print("╚" + "="*48 + "╝")
        
        results = {
            'Dependencies': cls.test_dependencies(),
            'YouTube Credentials': cls.test_youtube_credentials(),
            'Instagram Configuration': cls.test_instagram_username(),
            'File Permissions': cls.test_file_permissions(),
            'Disk Space': cls.test_disk_space(),
            'Internet Connection': cls.test_internet_connection(),
        }
        
        # Test Instagram account only if configured
        if results['Instagram Configuration']:
            results['Instagram Account'] = cls.test_instagram_connection()
        
        # Summary
        print("\n" + "="*50)
        print("Test Summary")
        print("="*50)
        
        for test_name, result in results.items():
            status = "✓ PASS" if result else "✗ FAIL"
            print(f"{status:8} {test_name}")
        
        all_passed = all(results.values())
        
        print("\n" + "="*50)
        if all_passed:
            print("✓ All tests passed! Ready to run bot.")
            print("\nTo start the bot, run:")
            print("  python bot.py")
        else:
            print("✗ Some tests failed. Fix issues above before running bot.")
            print("\nChecklist:")
            if not results.get('Dependencies'):
                print("  1. Install dependencies: pip install -r requirements.txt")
            if not results.get('YouTube Credentials'):
                print("  2. Download client_secret.json from Google Cloud Console")
            if not results.get('Instagram Configuration'):
                print("  3. Set INSTAGRAM_USERNAME environment variable")
            if not results.get('Internet Connection'):
                print("  4. Check your internet connection")
        print("="*50 + "\n")
        
        return all_passed


if __name__ == '__main__':
    success = BotTests.run_all_tests()
    sys.exit(0 if success else 1)
