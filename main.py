from fastapi import FastAPI, UploadFile, File, BackgroundTasks, Form
from rembg import remove, new_session

from fastapi.responses import FileResponse
import os


app = FastAPI()

# Directory to store processed images
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)
# app.mount("/processed_images", StaticFiles(directory=output_dir), name="processed_images")
#session = new_session("u2net_custom", model_path="C:\\Users\\ZVlad\\.u2net\\BiRefNet-general-epoch_244.onnx")


@app.post("/remove-background/")
async def remove_background(file: UploadFile, model: str = Form("u2net")):
    # Ensure the uploaded file is an image (you can add more validation)
    if not file.content_type.startswith("image/"):
        return {"error": "Invalid file format"}

    session = new_session(model)
    # Read the uploaded image file
    image_bytes = await file.read()

    # Process the image to remove the background using Rembg
    #output_image_bytes = remove(image_bytes, session=session)
    output_image_bytes = remove(image_bytes, session=session)

    # Save the processed image to a file
    output_filename = f"{output_dir}/{file.filename}"

    while os.path.exists(output_filename):
        output_filename = output_filename.split('.')
        output_filename = output_filename[0]+'1.'+output_filename[1]
    # output_filename  = f"processed_images/{file.filename.split('/')[-1]}"
    with open(output_filename, "wb") as output_file:
        output_file.write(output_image_bytes)

    return {"result": "Background removed successfully", "output_filename": output_filename}

    

@app.get("/download/{filename}")
async def download_processed_image(filename: str):
    file_path = os.path.join(output_dir, filename)
    # file_path = f"/output/{filename}"
    if not os.path.exists(file_path):
        return {"error": "File not found"}

    return FileResponse(file_path)


@app.get("/delete")
def deleteAll():
    os.rmdir("output")


