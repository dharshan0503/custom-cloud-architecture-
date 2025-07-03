import os
import shutil
import subprocess
from fastapi import FastAPI, UploadFile, File, Form, Query, HTTPException

from storage_manager import upload_file, list_files, delete_file  # Make sure this exists

app = FastAPI()

# Paths
UTM_TEMPLATE_DIR = "utm_templates/base.utm"
USER_VM_DIR = "user_vms"

# Ensure directories exist
os.makedirs(USER_VM_DIR, exist_ok=True)

# ----------- VM ENDPOINTS -----------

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
            print("Trying to open VM at path:", user_vm_path)  # 👈 Debug line

    try:
        subprocess.Popen(["open", user_vm_path])
        return {"message": f"VM for {username} started."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to start VM: {str(e)}")

# ----------- STORAGE ENDPOINTS -----------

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
    username: str = Query(...),
    filename: str = Query(...)
):
    result = delete_file(username, filename)
    return {"message": result}

@app.post("/start-vm")
def start_vm(username: str):
    import time
    import re

    # Sanitize username
    safe_username = re.sub(r'[^a-zA-Z0-9_-]', '_', username)
    user_vm_path = os.path.abspath(os.path.join(USER_VM_DIR, f"{safe_username}_vm.utm"))

    if not os.path.exists(user_vm_path):
        raise HTTPException(status_code=404, detail="VM not found.")

    try:
        print(f"Opening VM at: {user_vm_path}")
        subprocess.Popen(["open", user_vm_path])
        
        # Wait for 2–3 seconds to let UTM register the VM properly
        time.sleep(3)

        return {"message": f"VM for {username} started and UTM should now recognize it."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to start VM: {str(e)}")
