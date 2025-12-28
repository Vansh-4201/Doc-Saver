from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from uuid import uuid4
import os
from datetime import datetime

app = FastAPI(title="Image Storage API")

# ------------------ CONFIG ------------------

IMAGE_DIR = "images"
os.makedirs(IMAGE_DIR, exist_ok=True)

# ------------------ DATA MODEL ------------------

class ImageMeta(BaseModel):
    id: str
    filename: str
    content_type: str
    upload_time: datetime

# ------------------ IN-MEMORY DB ------------------

images_db: dict[str, ImageMeta] = {}

# ------------------ UPLOAD IMAGE ------------------

@app.post("/images", response_model=ImageMeta)
async def upload_image(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Only image files allowed")

    image_id = str(uuid4())
    file_extension = os.path.splitext(file.filename)[1]
    saved_filename = f"{image_id}{file_extension}"
    file_path = os.path.join(IMAGE_DIR, saved_filename)

    with open(file_path, "wb") as f:
        contents = await file.read()
        f.write(contents)

    metadata = ImageMeta(
        id=image_id,
        filename=saved_filename,
        content_type=file.content_type,
        upload_time=datetime.utcnow()
    )

    images_db[image_id] = metadata
    return metadata

# ------------------ LIST IMAGES ------------------

@app.get("/images", response_model=list[ImageMeta])
def list_images():
    return list(images_db.values())

# ------------------ GET IMAGE FILE ------------------

@app.get("/images/{image_id}/file")
def get_image_file(image_id: str):
    image = images_db.get(image_id)
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")

    file_path = os.path.join(IMAGE_DIR, image.filename)
    return FileResponse(file_path, media_type=image.content_type)

# ------------------ DELETE IMAGE ------------------

@app.delete("/images/{image_id}")
def delete_image(image_id: str):
    image = images_db.pop(image_id, None)
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")

    file_path = os.path.join(IMAGE_DIR, image.filename)
    if os.path.exists(file_path):
        os.remove(file_path)

    return {"message": "Image deleted successfully"}
