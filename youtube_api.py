from googleapiclient.discovery import build
import socket

socket.setdefaulttimeout(20)

API_KEY = "AIzaSyC_sormTnUspp2deDQLVZg3Sz2_J0G4eqk"

youtube = build(
    "youtube",
    "v3",
    developerKey=API_KEY
)

def get_comments(video_id):

    comments = []

    request = youtube.commentThreads().list(
    part="snippet",
    videoId=video_id,
    maxResults=100,
    order="time"
    )

    response = request.execute()

    for item in response["items"]:
        comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
        comments.append(comment)

    return comments