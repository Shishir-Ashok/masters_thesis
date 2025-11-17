import os
import requests
import tarfile
from PIL import Image

links = [
    'https://nihcc.box.com/shared/static/vfk49d74nhbxq3nqjg0900w5nvkorp5c.gz',
    'https://nihcc.box.com/shared/static/i28rlmbvmfjbl8p2n3ril0pptcmcu9d1.gz',
    'https://nihcc.box.com/shared/static/f1t00wrtdk94satdfb9olcolqx20z2jp.gz',
    'https://nihcc.box.com/shared/static/0aowwzs5lhjrceb3qp67ahp0rd1l1etg.gz',
    'https://nihcc.box.com/shared/static/v5e3goj22zr6h8tzualxfsqlqaygfbsn.gz',
    'https://nihcc.box.com/shared/static/asi7ikud9jwnkrnkj99jnpfkjdes7l6l.gz',
    'https://nihcc.box.com/shared/static/jn1b4mw4n6lnh74ovmcjb8y48h8xj07n.gz',
    'https://nihcc.box.com/shared/static/tvpxmn7qyrgl0w8wfh9kqfjskv6nmm1j.gz',
    'https://nihcc.box.com/shared/static/upyy3ml7qdumlgk2rfcvlb9k6gvqq2pj.gz',
    'https://nihcc.box.com/shared/static/l6nilvfa9cg3s28tqv1qc1olm3gnz54p.gz',
    'https://nihcc.box.com/shared/static/hhq8fkdgvcari67vfhs7ppg2w6ni4jze.gz',
    'https://nihcc.box.com/shared/static/ioqwiy20ihqwyr8pf4c24eazhh281pbu.gz'
]

DOWNLOAD_DIR = 'data/downloaded_archives'
EXTRACT_DIR = 'data/images'
RESIZED_DIR = 'data/images_resized'
IMG_SIZE = (224, 224)

os.makedirs(DOWNLOAD_DIR, exist_ok=True)
os.makedirs(EXTRACT_DIR, exist_ok=True)
os.makedirs(RESIZED_DIR, exist_ok=True)

def download_file(url, save_path):
    if os.path.exists(save_path):
        print(f"Already downloaded {save_path}")
        return
    print(f"Downloading {url}")
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(save_path, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
    print(f"Downloaded to {save_path}")

def extract_archive(archive_path, extract_to):
    print(f"Extracting {archive_path} ...")
    with tarfile.open(archive_path, 'r:gz') as tar:
        tar.extractall(path=extract_to)
    print(f"Extracted {archive_path}")

def resize_images(src_dir, dst_dir):
    for root, _, files in os.walk(src_dir):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                src_path = os.path.join(root, file)
                rel_path = os.path.relpath(src_path, src_dir)
                dst_path = os.path.join(dst_dir, rel_path)
                os.makedirs(os.path.dirname(dst_path), exist_ok=True)
                try:
                    with Image.open(src_path) as img:
                        img = img.convert('RGB')
                        img = img.resize(IMG_SIZE, Image.BILINEAR)
                        img.save(dst_path)
                except Exception as e:
                    print(f"Error resizing {src_path}: {e}")

archive_paths = []
for i, url in enumerate(links, start=1):
    archive_name = f"images_{str(i).zfill(2)}.tar.gz"
    save_path = os.path.join(DOWNLOAD_DIR, archive_name)
    download_file(url, save_path)
    archive_paths.append(save_path)

for archive_path in archive_paths:
    extract_archive(archive_path, EXTRACT_DIR)

resize_images(EXTRACT_DIR, RESIZED_DIR)

print("All files downloaded, extracted, and resized successfully.")
