import os
import uuid

def save_temp_file(directory, file_bytes, suffix):
    os.makedirs(directory, exist_ok=True)
    filename = f"{uuid.uuid4()}{suffix}"
    file_path = os.path.join(directory, filename)

    with open(file_path, "wb") as f:
        f.write(file_bytes)

    return file_path
