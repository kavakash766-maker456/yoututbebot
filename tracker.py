import os
import json
from datetime import datetime

class UploadTracker:
    """
    Tracks uploaded videos to prevent duplicates
    """
    def __init__(self, tracker_file='uploaded_videos.json'):
        self.tracker_file = tracker_file
        self.uploaded_videos = self._load_tracker()

    def _load_tracker(self):
        """Load the tracking file"""
        if os.path.exists(self.tracker_file):
            try:
                with open(self.tracker_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return {}
        return {}

    def _save_tracker(self):
        """Save the tracking file"""
        with open(self.tracker_file, 'w') as f:
            json.dump(self.uploaded_videos, f, indent=2)

    def is_uploaded(self, video_id):
        """Check if a video has been uploaded"""
        return video_id in self.uploaded_videos

    def mark_as_uploaded(self, video_id, youtube_url):
        """Mark a video as uploaded"""
        self.uploaded_videos[video_id] = {
            'youtube_url': youtube_url,
            'upload_time': datetime.now().isoformat(),
            'instagram_id': video_id
        }
        self._save_tracker()

    def get_upload_history(self):
        """Get all uploaded videos"""
        return self.uploaded_videos

    def count_uploaded(self):
        """Get count of uploaded videos"""
        return len(self.uploaded_videos)
