BASE = {
    "quiet": True,
    "noplaylist": True,
    "retries": 5,
    "fragment_retries": 5,
    "source_address": "0.0.0.0",
    "sleep_interval_requests": 1,
    "extractor_args": {
        "youtube": {"player_client": ["default", "-tv_simply", "-android_sdkless"]},
    },
}

def audio_options(user_id):
    return {
        **BASE,
        "format": "bestaudio/best",
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
        "outtmpl": f"downloads/{user_id}.%(ext)s",
    }

def video_options(user_id, quality):
    return {
        **BASE,
        "format": f"bv*[height<={quality}]+ba/b[height<={quality}]",
        "outtmpl": f"downloads/{user_id}.%(ext)s",
        "merge_output_format": "mp4",
    }