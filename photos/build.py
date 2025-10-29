import os
import tomllib
import yaml

from .album import Album


with open(os.path.join(os.path.dirname(__file__), "..", "build.conf.toml"), "rb") as conf_file:
    config = tomllib.load(conf_file)

IMG_DIR = config["base"].get("img_dir", "img")
OUTPUT_DIR = config["base"].get("output_dir", "output")

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)
for dir_name in os.listdir(IMG_DIR):
    if os.path.exists(os.path.join(IMG_DIR, "album.yaml")):
        with open(os.path.join(IMG_DIR, "album.yaml"), "r") as f:
            album_meta = yaml.load(f, Loader=yaml.SafeLoader)
    else:
        album_meta = {"title": dir_name}
    img_subdir = os.path.join(IMG_DIR, dir_name)
    if not os.path.isdir(img_subdir):
        continue
    out_subdir = os.path.join(OUTPUT_DIR, dir_name)
    os.makedirs(out_subdir, exist_ok=True)
    photos = []
    for fname in os.listdir(img_subdir):
        if fname.lower().endswith("-image.yaml"):
            meta_path = os.path.join(img_subdir, fname)
            with open(meta_path, "r") as f:
                photos.append(yaml.load(f, Loader=yaml.SafeLoader))
    
    html = Album(album_meta["title"], photos).render()
    print(html)
    with open(os.path.join(out_subdir, "index.html"), "w") as f:
        f.write(html)

