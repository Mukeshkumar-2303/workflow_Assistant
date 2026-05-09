import os
import json


def save_json(file_path, data):

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


def read_file(file_path):

    with open(file_path, "r") as file:
        return file.read()


def write_file(file_path, content):

    with open(file_path, "w") as file:
        file.write(content)


def ensure_directory(path):

    os.makedirs(path, exist_ok=True)