import json
from fastapi import FastAPI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/postits")
def res():
    with open("postits.json", "r", encoding = "utf-8") as f:
        notes = json.load(f)
    return notes
@app.post("/postits")
def create(text : str):
    with open("postits.json", "r", encoding = "utf-8") as f:
        notes = json.load(f)
    notes.append({"text" : text, "done" : False})
    with open("postits.json", "w", encoding = "utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)
@app.delete("/postits")
def delete(index : int):
    with open("postits.json", "r", encoding = "utf-8") as f:
        notes = json.load(f)
    notes.pop(index)
    with open("postits.json", "w", encoding = "utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)