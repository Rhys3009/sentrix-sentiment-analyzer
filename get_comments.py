import urllib.request
import json

def simple_sentiment(text):
    text = text.lower()

    positive_words = ["good", "great", "love", "awesome", "amazing", "nice", "best"]
    negative_words = ["bad", "hate", "worst", "terrible", "awful"]

    pos = any(word in text for word in positive_words)
    neg = any(word in text for word in negative_words)

    if pos and neg:
        return "MIXED"
    elif pos:
        return "POSITIVE"
    elif neg:
        return "NEGATIVE"
    else:
        return "NEUTRAL"

def get_comments(video_id):
    try:
        url = f"https://www.googleapis.com/youtube/v3/commentThreads?part=snippet&videoId={video_id}&maxResults=10&key={YOUTUBE_API_KEY}"
        
        response = urllib.request.urlopen(url)
        data = json.loads(response.read())
        
        comments = []
        for item in data.get("items", []):
            comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
            comments.append(comment)
        
        print("COMMENTS:", comments)  # 🔥 DEBUG
        
        return comments

    except Exception as e:
        print("ERROR:", str(e))
        return []