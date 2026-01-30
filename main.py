from fastapi import FastAPI, HTTPException
from youtube_transcript_api import YouTubeTranscriptApi
from pydantic import BaseModel

app = FastAPI()

@app.get("/transcript/")
def get_transcript(video_id: str):
    try:
        # Descarga subtítulos en español o autogenerados
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=['es', 'es-419'])
        
        # Une todo el texto en un solo bloque limpio
        full_text = " ".join([t['text'] for t in transcript])
        
        return {"status": "success", "video_id": video_id, "text": full_text}
        
    except Exception as e:
        # Devuelve error 404 si no hay subtítulos o el video no existe
        raise HTTPException(status_code=404, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)