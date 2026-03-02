import os
import pickle
import logging
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.api_resources import discovery

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

class YouTubeHandler:
    """
    Handles uploading videos to YouTube
    """
    def __init__(self, credentials_file='client_secret.json', token_file='token.pickle'):
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.youtube = None
        self._authenticate()

    def _authenticate(self):
        """
        Authenticate with YouTube API
        """
        creds = None
        
        # Load existing token if available
        if os.path.exists(self.token_file):
            try:
                with open(self.token_file, 'rb') as token:
                    creds = pickle.load(token)
                    logger.info("Loaded existing credentials")
            except Exception as e:
                logger.warning(f"Could not load token: {str(e)}")

        # If no valid credentials, get new ones
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
                logger.info("Refreshed credentials")
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file,
                    SCOPES
                )
                creds = flow.run_local_server(port=8080)
                logger.info("Created new credentials")

            # Save credentials for future use
            with open(self.token_file, 'wb') as token:
                pickle.dump(creds, token)

        # Build YouTube client
        try:
            import googleapiclient.discovery as discovery
            self.youtube = discovery.build('youtube', 'v3', credentials=creds)
            logger.info("YouTube API client initialized")
        except Exception as e:
            logger.error(f"Error initializing YouTube API: {str(e)}")
            raise

    def upload_video(self, video_file, title, description, tags=None, category_id='22'):
        """
        Upload a video to YouTube
        
        Args:
            video_file: Path to the video file
            title: Video title
            description: Video description
            tags: List of tags/keywords
            category_id: YouTube category ID (22 = People & Blogs by default)
        
        Returns:
            Video ID if successful, None otherwise
        """
        try:
            if not os.path.exists(video_file):
                raise FileNotFoundError(f"Video file not found: {video_file}")

            logger.info(f"Starting upload of {video_file}")
            
            # Prepare request body
            request_body = {
                'snippet': {
                    'title': title,
                    'description': description,
                    'tags': tags or [],
                    'categoryId': category_id
                },
                'status': {
                    'privacyStatus': 'public'
                }
            }

            # Prepare media upload
            from googleapiclient.http import MediaFileUpload
            media = MediaFileUpload(
                video_file,
                mimetype='video/mp4',
                resumable=True,
                chunksize=8 * 1024 * 1024  # 8MB chunks
            )

            # Execute upload
            request = self.youtube.videos().insert(
                part='snippet,status',
                body=request_body,
                media_body=media
            )

            response = None
            while response is None:
                status, response = request.next_chunk()
                if status:
                    progress = int(status.progress() * 100)
                    logger.info(f"Upload progress: {progress}%")

            video_id = response['id']
            logger.info(f"Video uploaded successfully. Video ID: {video_id}")
            logger.info(f"Video URL: https://www.youtube.com/watch?v={video_id}")
            
            return video_id

        except FileNotFoundError as e:
            logger.error(f"Video file error: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Error uploading video: {str(e)}")
            raise

    def get_channel_title(self):
        """
        Get the channel title
        """
        try:
            request = self.youtube.channels().list(
                part='snippet',
                mine=True
            )
            response = request.execute()
            
            if response['items']:
                return response['items'][0]['snippet']['title']
            return None
        except Exception as e:
            logger.error(f"Error getting channel info: {str(e)}")
            return None
