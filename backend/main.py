# vmcreation.py

import os
import shutil
import subprocess
from fastapi import FastAPI, UploadFile, File, Form, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from storage_manager import upload_file, list_files, delete_file
from auth import router as auth_router  # Auth router for signup/login
from fastapi.responses import StreamingResponse
import io
app = FastAPI()
STORAGE_BASE = "local_storage"

# ----------------- CORS for Frontend (React) -----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------- Include Auth Routes -----------------
app.include_router(auth_router)

# ----------------- Paths -----------------
UTM_TEMPLATE_DIR = "utm_templates/base.utm"  # VM base template
USER_VM_DIR = "user_vms"                     # Per-user VMs

os.makedirs(USER_VM_DIR, exist_ok=True)      # Ensure VM directory exists

# ----------------- File Upload -----------------
@app.post("/upload-file")
async def upload_file_api(
    username: str = Form(...),
    file: UploadFile = File(...)
):
    file_bytes = await file.read()
    result = upload_file(username, file.filename, file_bytes)
    return {"message": result}

@app.get("/list-files/{username}")
def list_files_api(username: str):
    files = list_files(username)
    return {"files": files}

@app.delete("/delete-file")
def delete_file_api(
    username: str = Query(..., description="Username (bucket name)"),
    filename: str = Query(..., description="Filename to delete")
):
    result = delete_file(username, filename)
    return {"message": result}

# ----------------- VM Management -----------------
@app.post("/create-vm")
def create_vm(username: str):
    user_vm_path = os.path.join(USER_VM_DIR, f"{username}_vm.utm")
    if os.path.exists(user_vm_path):
        raise HTTPException(status_code=400, detail="VM already exists for this user.")

    shutil.copytree(UTM_TEMPLATE_DIR, user_vm_path)
    return {"message": f"VM created at {user_vm_path}"}

@app.delete("/delete-vm")
def delete_vm(username: str):
    user_vm_path = os.path.join(USER_VM_DIR, f"{username}_vm.utm")
    if not os.path.exists(user_vm_path):
        raise HTTPException(status_code=404, detail="VM not found.")

    shutil.rmtree(user_vm_path)
    return {"message": f"VM for {username} deleted."}

@app.post("/start-vm")
def start_vm(username: str):
    user_vm_path = os.path.join(USER_VM_DIR, f"{username}_vm.utm")
    if not os.path.exists(user_vm_path):
        raise HTTPException(status_code=404, detail="VM not found.")

    try:
        subprocess.Popen(["open", user_vm_path])  # MacOS only
        return {"message": f"VM for {username} started."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to start VM: {str(e)}")

@app.get("/download-file")
def download_file(username: str, filename: str):
    from storage_manager import get_file, sanitize_bucket_name

    bucket = sanitize_bucket_name(username)
    try:
        file_obj = get_file(bucket, filename)
        return StreamingResponse(io.BytesIO(file_obj), media_type="application/octet-stream", headers={
            "Content-Disposition": f"attachment; filename={filename}"
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Download failed: {str(e)}")