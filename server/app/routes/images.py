from fastapi import APIRouter
import os

router = APIRouter()

UPLOAD_DIR = "uploads"

@router.get("/images")
def list_images():

    files = []

    for file in os.listdir(UPLOAD_DIR):
        files.append(file)

    return files