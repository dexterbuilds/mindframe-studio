"""Put one of our drawn thumbnails on a YouTube video that is already uploaded (by hand, through the Set thumbnail
workflow: the YouTube keys live only in GitHub secrets).

  python tools/set_thumbnail.py VIDEO_ID channels/kids_stories/thumbs/mix-2.jpg

Long-form only: YouTube gives custom Shorts thumbnails to Partner Program channels only (research/2026-12-18.md).
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from studio.common import env  # noqa: E402


def main(video_id, image):
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload

    path = pathlib.Path(image)
    if not path.is_file():
        sys.exit(f"no such image: {image}")
    creds = Credentials(None, refresh_token=env("YT_REFRESH_TOKEN", True), client_id=env("YT_CLIENT_ID", True),
                        client_secret=env("YT_CLIENT_SECRET", True), token_uri="https://oauth2.googleapis.com/token",
                        scopes=["https://www.googleapis.com/auth/youtube.upload"])
    yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
    res = yt.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(path), mimetype="image/jpeg")).execute()
    urls = {k: v.get("url") for k, v in (res.get("items") or [{}])[0].items()}
    print(f"thumbnail set on {video_id} from {path}: {urls.get('maxres') or urls.get('high') or urls}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
