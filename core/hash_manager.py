import hashlib
import os
import json


def calculate_file_hash(file_path):
    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            sha256_hash.update(chunk)

    return sha256_hash.hexdigest()


def create_baseline(folder_path, baseline_file):
    baseline = {}

    for root, directories, files in os.walk(folder_path):
        for file_name in files:
            file_path = os.path.join(root, file_name)

            file_hash = calculate_file_hash(file_path)

            baseline[file_path] = file_hash

    with open(baseline_file, "w") as file:
        json.dump(baseline, file, indent=4)

    print("Baseline created successfully!")