import instaloader
import os
import shutil
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class InstagramHandler:
    """
    Handles downloading videos from Instagram
    """
    def __init__(self, download_folder='instagram_videos'):
        self.download_folder = download_folder
        self.loader = instaloader.Instaloader(
            download_videos=True,
            download_geotags=False,
            download_captions=True,
            save_metadata=False
        )
        self._create_download_folder()

    def _create_download_folder(self):
        """Create download folder if it doesn't exist"""
        if not os.path.exists(self.download_folder):
            os.makedirs(self.download_folder)

    def get_latest_videos(self, username, max_videos=5):
        """
        Fetch latest videos from Instagram account
        Returns list of video info dictionaries
        """
        try:
            logger.info(f"Fetching latest videos from {username}")
            profile = instaloader.Profile.from_username(self.loader.context, username)
            
            videos = []
            post_count = 0
            
            for post in profile.get_posts():
                # Only include video posts (reels, videos)
                if not post.is_video:
                    continue
                
                video_info = {
                    'post_id': post.post_id,
                    'shortcode': post.shortcode,
                    'caption': post.caption if post.caption else '',
                    'likes': post.likes,
                    'comments': post.comments,
                    'timestamp': post.date_utc.isoformat()
                }
                videos.append(video_info)
                post_count += 1
                
                if post_count >= max_videos:
                    break
            
            logger.info(f"Found {len(videos)} videos")
            return videos
            
        except Exception as e:
            logger.error(f"Error fetching videos from Instagram: {str(e)}")
            raise

    def download_video(self, username, shortcode):
        """
        Download a specific video by shortcode
        Returns path to the downloaded video file
        """
        try:
            logger.info(f"Downloading video {shortcode} from {username}")
            
            # Create temporary folder for download
            temp_folder = os.path.join(self.download_folder, shortcode)
            if os.path.exists(temp_folder):
                shutil.rmtree(temp_folder)
            os.makedirs(temp_folder)
            
            # Download the post
            post = instaloader.Post.from_shortcode(self.loader.context, shortcode)
            
            # Download video
            self.loader.download_post(post, target=temp_folder)
            
            # Find the video file
            video_file = self._find_video_file(temp_folder)
            
            if not video_file:
                raise Exception("Video file not found after download")
            
            logger.info(f"Video downloaded successfully: {video_file}")
            return video_file
            
        except Exception as e:
            logger.error(f"Error downloading video {shortcode}: {str(e)}")
            raise

    def _find_video_file(self, folder):
        """
        Find the video file in the folder
        Returns the path to the video file
        """
        video_extensions = ['.mp4', '.mkv', '.mov', '.flv']
        
        for root, dirs, files in os.walk(folder):
            for file in files:
                if any(file.lower().endswith(ext) for ext in video_extensions):
                    return os.path.join(root, file)
        
        return None

    def cleanup_download(self, folder):
        """Clean up downloaded files"""
        try:
            if os.path.exists(folder):
                shutil.rmtree(folder)
                logger.info(f"Cleaned up {folder}")
        except Exception as e:
            logger.error(f"Error cleaning up {folder}: {str(e)}")
