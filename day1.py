from pytube import YouTube
import re

def clean_youtube_url(url):
    # Extract the video ID using regex (works for both full and short URLs)
    video_id_match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11})", url)
    if video_id_match:
        video_id = video_id_match.group(1)
        # Construct clean URL
        return f"https://www.youtube.com/watch?v={video_id}"
    else:
        return url  # Return original if no video ID found

def download_video(url):
    try:
        clean_url = clean_youtube_url(url)
        yt = YouTube(clean_url)
        print(f"Title: {yt.title}")
        stream = yt.streams.get_highest_resolution()
        stream.download()
        print("Download complete!")
    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    video_url = input("Enter YouTube video URL: ")
    download_video(video_url)
