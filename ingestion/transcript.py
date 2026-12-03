
import re
from urllib.parse import urlparse, parse_qs

from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url: str) -> str:
    """
    Extract the YouTube video ID from a URL.
    Supports youtube.com, youtu.be and Shorts URLs.
    """

    parsed_url = urlparse(url)

    if parsed_url.hostname in ("youtu.be", "www.youtu.be"):
        return parsed_url.path.strip("/")

    if parsed_url.hostname and parsed_url.hostname.endswith("youtube.com"):
        if parsed_url.path == "/watch":
            return parse_qs(parsed_url.query).get("v", [""])[0]

        match = re.match(r"/(shorts|embed|live)/([^/?]+)", parsed_url.path)

        if match:
            return match.group(2)

    raise ValueError("Invalid YouTube URL")


def extract_transcript(video_url: str):
    """
    Fetch the transcript of a YouTube video.
    """

    video_id = extract_video_id(video_url)

    api = YouTubeTranscriptApi()

    transcript = api.fetch(
        video_id,
        languages=["en", "hi"]
    )

    return transcript.to_raw_data()


if __name__ == "__main__":

    video_url = input("Enter YouTube video URL: ")

    try:
        transcript_data = extract_transcript(video_url)

        print("\nTranscript extracted successfully!")
        print(f"Total transcript segments: {len(transcript_data)}")

        print("\nFirst 5 segments:\n")

        for segment in transcript_data[:5]:
            print(
                f"[{segment['start']:.2f}s] "
                f"{segment['text']}"
            )

        # Save transcript to a text file
        with open("data/transcript.txt", "w", encoding="utf-8") as file:

            for segment in transcript_data:
                file.write(
                    f"[{segment['start']:.2f}s] "
                    f"{segment['text']}\n"
                )

        print("\nTranscript saved to data/transcript.txt")

    except Exception as error:
        print(f"\nError extracting transcript: {error}")
