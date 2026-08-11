
import os

media_dir = r'media\recipes'
for f in os.listdir(media_dir):
    path = os.path.join(media_dir, f)
    if os.path.isfile(path):
        print(f"{f}: {os.path.getsize(path)}")
