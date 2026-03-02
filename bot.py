#!/usr/bin/env python3
"""
Instagram to YouTube Bot
Automatically downloads videos from Instagram and uploads them to YouTube every 30 minutes
"""

import os
import time
import schedule
import logging
import sys
from datetime import datetime
from pathlib import Path

# Load environment variables from .env file if it exists
env_file = Path('.env')
if env_file.exists():
    from dotenv import load_dotenv
    load_dotenv(env_file)

from instagram_handler import InstagramHandler
from youtube_handler import YouTubeHandler
from tracker import UploadTracker

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class InstagramToYouTubeBot:
    """
    Main bot class that handles the automation
    """
    def __init__(self, instagram_username, youtube_api_credentials='client_secret.json'):
        self.instagram_username = instagram_username
        self.instagram_handler = InstagramHandler()
        self.youtube_handler = YouTubeHandler(credentials_file=youtube_api_credentials)
        self.tracker = UploadTracker()
        self.current_video_index = 0
        self.available_videos = []

    def fetch_videos_from_instagram(self):
        """
        Fetch available videos from Instagram
        """
        try:
            logger.info(f"Fetching videos from {self.instagram_username}")
            videos = self.instagram_handler.get_latest_videos(
                self.instagram_username,
                max_videos=10
            )
            
            # Filter out already uploaded videos
            available = [v for v in videos if not self.tracker.is_uploaded(v['post_id'])]
            
            logger.info(f"Found {len(available)} new videos to upload")
            self.available_videos = available
            return len(available) > 0
            
        except Exception as e:
            logger.error(f"Error fetching videos: {str(e)}")
            return False

    def upload_next_video(self):
        """
        Upload the next available video to YouTube
        """
        try:
            # If no videos available, fetch new ones
            if not self.available_videos:
                logger.info("No available videos in cache, fetching from Instagram...")
                if not self.fetch_videos_from_instagram():
                    logger.warning("No new videos found on Instagram")
                    return False

            if not self.available_videos:
                logger.warning("No videos available for upload")
                return False

            # Get next video
            video_info = self.available_videos[self.current_video_index]
            logger.info(f"Processing video: {video_info['shortcode']}")

            # Download video from Instagram
            try:
                video_file = self.instagram_handler.download_video(
                    self.instagram_username,
                    video_info['shortcode']
                )
            except Exception as e:
                logger.error(f"Failed to download video {video_info['shortcode']}: {str(e)}")
                self.current_video_index += 1
                return False

            # Prepare title and description
            title = self._prepare_title(video_info)
            description = self._prepare_description(video_info)

            # Upload to YouTube
            try:
                video_id = self.youtube_handler.upload_video(
                    video_file,
                    title,
                    description,
                    tags=['instagram', 'reels', self.instagram_username]
                )
                
                youtube_url = f"https://www.youtube.com/watch?v={video_id}"
                
                # Track the upload
                self.tracker.mark_as_uploaded(video_info['post_id'], youtube_url)
                
                logger.info(f"✓ Successfully uploaded video to YouTube: {youtube_url}")
                
                # Clean up downloaded files
                folder = os.path.join(self.instagram_handler.download_folder, video_info['shortcode'])
                self.instagram_handler.cleanup_download(folder)
                
                # Move to next video
                self.current_video_index += 1
                
                return True

            except Exception as e:
                logger.error(f"Failed to upload video to YouTube: {str(e)}")
                self.current_video_index += 1
                return False

        except Exception as e:
            logger.error(f"Error in upload process: {str(e)}")
            return False

    def _prepare_title(self, video_info):
        """Prepare video title for YouTube"""
        caption = video_info.get('caption', '')
        if caption:
            # Use first 100 characters of caption as title
            title = caption.split('\n')[0][:100]
        else:
            title = f"Video from {self.instagram_username}"
        
        return title.strip()

    def _prepare_description(self, video_info):
        """Prepare video description for YouTube"""
        caption = video_info.get('caption', '')
        timestamp = video_info.get('timestamp', '')
        
        description = f"Posted by: @{self.instagram_username}\n\n"
        
        if caption:
            description += f"Original caption:\n{caption}\n\n"
        
        description += f"Posted on: {timestamp}\n"
        description += f"Likes: {video_info.get('likes', 0)}\n"
        description += f"Comments: {video_info.get('comments', 0)}\n\n"
        description += "Video reposted from Instagram"
        
        return description

    def run_once(self):
        """Run a single upload cycle"""
        logger.info("=" * 50)
        logger.info(f"Starting upload cycle at {datetime.now()}")
        logger.info("=" * 50)
        
        success = self.upload_next_video()
        
        logger.info(f"Total videos uploaded so far: {self.tracker.count_uploaded()}")
        logger.info("=" * 50)
        
        return success

    def start(self):
        """Start the bot with scheduling"""
        logger.info("Starting Instagram to YouTube Bot")
        logger.info(f"Target Instagram account: {self.instagram_username}")
        logger.info(f"Upload interval: 30 minutes")
        
        try:
            # Upload first video immediately
            logger.info("Uploading first video immediately...")
            self.run_once()
            
            # Schedule subsequent uploads every 30 minutes
            schedule.every(30).minutes.do(self.run_once)
            
            logger.info("Bot is running. Press Ctrl+C to stop.")
            
            # Keep the scheduler running
            while True:
                schedule.run_pending()
                time.sleep(1)
                
        except KeyboardInterrupt:
            logger.info("Bot stopped by user")
        except Exception as e:
            logger.error(f"Fatal error: {str(e)}")
            raise


def main():
    """
    Main entry point
    """
    # Configuration
    INSTAGRAM_USERNAME = os.getenv('INSTAGRAM_USERNAME', 'target_username')
    YOUTUBE_CREDENTIALS = os.getenv('YOUTUBE_CREDENTIALS', 'client_secret.json')
    
    if INSTAGRAM_USERNAME == 'target_username':
        logger.error("Instagram username not configured")
        print("\n❌ ERROR: INSTAGRAM_USERNAME is not set")
        print("\nSet it using ONE of these methods:")
        print("\n1. Environment variable (Linux/Mac):")
        print("   export INSTAGRAM_USERNAME=your_target_username")
        print("   python3 bot.py")
        print("\n2. Environment variable (Windows Command Prompt):")
        print("   set INSTAGRAM_USERNAME=your_target_username")
        print("   python bot.py")
        print("\n3. Environment variable (Windows PowerShell):")
        print("   $env:INSTAGRAM_USERNAME='your_target_username'")
        print("   python bot.py")
        print("\n4. Edit .env file:")
        print("   nano .env")
        print("   (Set: INSTAGRAM_USERNAME=your_target_username)")
        print("   python3 bot.py")
        print("\n5. Edit bot.py directly:")
        print("   nano bot.py")
        print("   (Change: INSTAGRAM_USERNAME = 'your_target_username')")
        print("   python3 bot.py")
        return
    
    if not os.path.exists(YOUTUBE_CREDENTIALS):
        logger.error(f"YouTube credentials file not found: {YOUTUBE_CREDENTIALS}")
        print(f"\n❌ ERROR: {YOUTUBE_CREDENTIALS} not found")
        print("\nFollowing the setup instructions to get your YouTube API credentials:")
        print("  See: YOUTUBE_API_SETUP.md")
        print("  Or:  SETUP_GUIDE.md")
        return

    logger.info(f"Starting bot for Instagram account: {INSTAGRAM_USERNAME}")
    logger.info(f"Using YouTube credentials: {YOUTUBE_CREDENTIALS}")

    # Initialize and start bot
    try:
        bot = InstagramToYouTubeBot(
            instagram_username=INSTAGRAM_USERNAME,
            youtube_api_credentials=YOUTUBE_CREDENTIALS
        )
        
        bot.start()
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}")
        raise


if __name__ == '__main__':
    main()
