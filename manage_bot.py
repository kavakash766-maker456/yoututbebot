#!/usr/bin/env python3
"""
Bot Management Utility
Provides helper commands for managing the Instagram to YouTube bot
"""

import os
import json
import sys
import argparse
from datetime import datetime

class BotManager:
    """Manage bot operations and data"""
    
    @staticmethod
    def show_upload_history(limit=None):
        """Show upload history"""
        if not os.path.exists('uploaded_videos.json'):
            print("No upload history found")
            return
        
        with open('uploaded_videos.json', 'r') as f:
            data = json.load(f)
        
        if not data:
            print("No videos uploaded yet")
            return
        
        print(f"\n📊 Upload History ({len(data)} videos)")
        print("=" * 80)
        
        items = list(data.items())
        if limit:
            items = items[-limit:]
        
        for i, (video_id, info) in enumerate(items, 1):
            upload_time = info.get('upload_time', 'Unknown')
            youtube_url = info.get('youtube_url', 'Unknown')
            
            print(f"\n{i}. Video ID: {video_id}")
            print(f"   Uploaded: {upload_time}")
            print(f"   YouTube: {youtube_url}")
        
        print("\n" + "=" * 80)
        print(f"Total: {len(data)} videos uploaded")

    @staticmethod
    def clear_history(confirm=False):
        """Clear upload history"""
        if not confirm:
            print("WARNING: This will clear all upload history!")
            response = input("Type 'yes' to confirm: ")
            if response.lower() != 'yes':
                print("Cancelled")
                return
        
        if os.path.exists('uploaded_videos.json'):
            os.remove('uploaded_videos.json')
            print("✓ Upload history cleared")
        else:
            print("No history file found")

    @staticmethod
    def reset_auth():
        """Reset YouTube authentication"""
        if os.path.exists('token.pickle'):
            response = input("Delete token.pickle and reset authentication? (yes/no): ")
            if response.lower() == 'yes':
                os.remove('token.pickle')
                print("✓ Authentication reset. Run bot.py to re-authorize.")
            else:
                print("Cancelled")
        else:
            print("No authentication token found")

    @staticmethod
    def show_log(lines=50):
        """Show recent log entries"""
        if not os.path.exists('bot.log'):
            print("No log file found")
            return
        
        with open('bot.log', 'r') as f:
            all_lines = f.readlines()
        
        recent_lines = all_lines[-lines:] if len(all_lines) > lines else all_lines
        
        print(f"\n📋 Recent Log Entries ({len(recent_lines)} lines)")
        print("=" * 80)
        print(''.join(recent_lines))
        print("=" * 80)

    @staticmethod
    def show_stats():
        """Show bot statistics"""
        print("\n📈 Bot Statistics")
        print("=" * 80)
        
        # Upload count
        if os.path.exists('uploaded_videos.json'):
            with open('uploaded_videos.json', 'r') as f:
                data = json.load(f)
            print(f"Total Videos Uploaded: {len(data)}")
            
            # Latest upload
            if data:
                latest = max(data.items(), key=lambda x: x[1]['upload_time'])
                print(f"Latest Upload: {latest[1]['upload_time']}")
        else:
            print("Total Videos Uploaded: 0")
        
        # Log file size
        if os.path.exists('bot.log'):
            size_mb = os.path.getsize('bot.log') / (1024*1024)
            print(f"Log File Size: {size_mb:.2f} MB")
        
        # Downloaded videos folder
        if os.path.exists('instagram_videos'):
            import shutil
            total_size = sum(
                os.path.getsize(os.path.join(dirpath, filename))
                for dirpath, dirs, files in os.walk('instagram_videos')
                for filename in files
            )
            size_mb = total_size / (1024*1024)
            print(f"Downloaded Videos Size: {size_mb:.2f} MB")
        
        # Files present
        files_status = []
        files_to_check = {
            'bot.py': 'Main bot script',
            'client_secret.json': 'YouTube credentials',
            'token.pickle': 'YouTube auth token',
            'uploaded_videos.json': 'Upload history',
        }
        
        print("\nFile Status:")
        for filename, description in files_to_check.items():
            exists = "✓" if os.path.exists(filename) else "✗"
            print(f"  {exists} {filename:25} ({description})")
        
        print("=" * 80)

    @staticmethod
    def cleanup():
        """Clean up temporary files"""
        print("\n🧹 Cleaning up temporary files...")
        
        removed = 0
        
        # Clean download folder
        if os.path.exists('instagram_videos'):
            import shutil
            shutil.rmtree('instagram_videos')
            print("✓ Removed instagram_videos folder")
            removed += 1
        
        # Clean Python cache
        import shutil
        if os.path.exists('__pycache__'):
            shutil.rmtree('__pycache__')
            print("✓ Removed __pycache__")
            removed += 1
        
        # Clean test file
        if os.path.exists('__test_permissions__.tmp'):
            os.remove('__test_permissions__.tmp')
            removed += 1
        
        if removed > 0:
            print(f"✓ Cleanup complete ({removed} items removed)")
        else:
            print("Nothing to clean")

    @staticmethod
    def show_help():
        """Show help information"""
        print("""
Bot Management Commands:

  python manage_bot.py status       - Show bot statistics
  python manage_bot.py history      - Show upload history (last 10)
  python manage_bot.py history 20   - Show last 20 uploads
  python manage_bot.py logs         - Show recent log entries
  python manage_bot.py logs 100     - Show last 100 log entries
  python manage_bot.py reset-auth   - Reset YouTube authentication
  python manage_bot.py clear        - Clear upload history
  python manage_bot.py cleanup      - Remove temporary files
  python manage_bot.py help         - Show this help

Examples:
  python manage_bot.py status              # Check how many videos uploaded
  python manage_bot.py history             # See which videos were uploaded
  python manage_bot.py logs                # Debug issues
  python manage_bot.py cleanup             # Free up disk space
        """)

def main():
    parser = argparse.ArgumentParser(description='Bot Management Utility')
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    subparsers.add_parser('status', help='Show bot statistics')
    subparsers.add_parser('history', help='Show upload history')
    subparsers.add_parser('logs', help='Show recent logs')
    subparsers.add_parser('reset-auth', help='Reset YouTube authentication')
    subparsers.add_parser('clear', help='Clear upload history')
    subparsers.add_parser('cleanup', help='Clean temporary files')
    subparsers.add_parser('help', help='Show help')
    
    args, extra_args = parser.parse_known_args()
    
    # Handle positional arguments for history and logs
    if args.command == 'history':
        limit = int(extra_args[0]) if extra_args else 10
        BotManager.show_upload_history(limit)
    elif args.command == 'logs':
        limit = int(extra_args[0]) if extra_args else 50
        BotManager.show_log(limit)
    elif args.command == 'status':
        BotManager.show_stats()
    elif args.command == 'reset-auth':
        BotManager.reset_auth()
    elif args.command == 'clear':
        BotManager.clear_history()
    elif args.command == 'cleanup':
        BotManager.cleanup()
    elif args.command == 'help' or args.command is None:
        BotManager.show_help()
    else:
        print(f"Unknown command: {args.command}")
        BotManager.show_help()

if __name__ == '__main__':
    main()
