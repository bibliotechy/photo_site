import os
import yaml
import tomllib

with open(os.path.join(os.path.dirname(__file__), "..", "build.conf.toml"), "rb") as conf_file:
    config = tomllib.load(conf_file)

IMG_DIR = config["base"].get("img_dir", "img")
OUTPUT_DIR = config["base"].get("output_dir", "output")


for dir_name in os.listdir(IMG_DIR):
    img_subdir = os.path.join(IMG_DIR, dir_name)
    if not os.path.isdir(img_subdir):
        continue
    images = []
    metadata_files = []
    for fname in os.listdir(img_subdir):
        if fname.lower().endswith((".jpg", ".jpeg", ".png", ".avif")):
            img_path = os.path.join(img_subdir, fname)
            metadata = {"title":"", "description":"", "date":"", "file" : img_path }
            meta_path = os.path.join(img_subdir, os.path.splitext(fname)[0] + "-image.yaml")
            if not os.path.exists(meta_path):
                with open(meta_path, "w") as f:
                    yaml.dump(metadata, f)