import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration management for the bot"""
    
    # Instagram Configuration
    INSTAGRAM_USERNAME = os.getenv('INSTAGRAM_USERNAME', 'target_username')
    INSTAGRAM_DOWNLOAD_FOLDER = os.getenv('INSTAGRAM_DOWNLOAD_FOLDER', 'instagram_videos')
    INSTAGRAM_MAX_VIDEOS = int(os.getenv('INSTAGRAM_MAX_VIDEOS', '10'))
    
    # YouTube Configuration
    YOUTUBE_CREDENTIALS_FILE = os.getenv('YOUTUBE_CREDENTIALS', 'client_secret.json')
    YOUTUBE_TOKEN_FILE = os.getenv('YOUTUBE_TOKEN', 'token.pickle')
    YOUTUBE_PRIVACY_STATUS = os.getenv('YOUTUBE_PRIVACY_STATUS', 'public')
    YOUTUBE_CATEGORY_ID = os.getenv('YOUTUBE_CATEGORY_ID', '22')  # People & Blogs
    
    # Upload Schedule
    UPLOAD_INTERVAL_MINUTES = int(os.getenv('UPLOAD_INTERVAL_MINUTES', '30'))
    UPLOAD_IMMEDIATELY = os.getenv('UPLOAD_IMMEDIATELY', 'true').lower() == 'true'
    
    # Upload Details
    YOUTUBE_DEFAULT_TITLE = os.getenv('YOUTUBE_DEFAULT_TITLE', 'Video from Instagram')
    YOUTUBE_DEFAULT_TAGS = os.getenv('YOUTUBE_DEFAULT_TAGS', 'instagram,reels,video').split(',')
    
    # Tracking & Logging
    TRACKER_FILE = os.getenv('TRACKER_FILE', 'uploaded_videos.json')
    LOG_FILE = os.getenv('LOG_FILE', 'bot.log')
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # Error Handling & Retry
    MAX_RETRIES = int(os.getenv('MAX_RETRIES', '3'))
    RETRY_DELAY_SECONDS = int(os.getenv('RETRY_DELAY_SECONDS', '60'))
    UPLOAD_CHUNK_SIZE_MB = int(os.getenv('UPLOAD_CHUNK_SIZE_MB', '8'))
    
    # Cleanup
    CLEANUP_AFTER_UPLOAD = os.getenv('CLEANUP_AFTER_UPLOAD', 'true').lower() == 'true'
    
    @classmethod
    def validate(cls):
        """Validate configuration"""
        errors = []
        
        if cls.INSTAGRAM_USERNAME == 'target_username':
            errors.append('INSTAGRAM_USERNAME is not configured')
        
        if not os.path.exists(cls.YOUTUBE_CREDENTIALS_FILE):
            errors.append(f'YouTube credentials file not found: {cls.YOUTUBE_CREDENTIALS_FILE}')
        
        if cls.UPLOAD_INTERVAL_MINUTES < 1:
            errors.append('UPLOAD_INTERVAL_MINUTES must be at least 1')
        
        if cls.MAX_RETRIES < 0:
            errors.append('MAX_RETRIES cannot be negative')
        
        return errors
    
    @classmethod
    def get_summary(cls):
        """Get a summary of current configuration"""
        return {
            'instagram_username': cls.INSTAGRAM_USERNAME,
            'upload_interval_minutes': cls.UPLOAD_INTERVAL_MINUTES,
            'upload_immediately': cls.UPLOAD_IMMEDIATELY,
            'youtube_privacy_status': cls.YOUTUBE_PRIVACY_STATUS,
            'youtube_category_id': cls.YOUTUBE_CATEGORY_ID,
            'max_instagram_videos': cls.INSTAGRAM_MAX_VIDEOS,
            'max_retries': cls.MAX_RETRIES,
            'cleanup_after_upload': cls.CLEANUP_AFTER_UPLOAD,
        }
