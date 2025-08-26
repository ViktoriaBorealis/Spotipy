# -*- coding: utf-8 -*-
"""
Created on Fri Jun 30 21:08:24 2023

@author: teodo
"""

import urllib.request
import json

try:
    with open("Downloadedpngs.json", "r") as f:
        USED_ARTWORK = json.load(f)
        print("File: Found")
        print(USED_ARTWORK)
except FileNotFoundError:
    pass


count=0
for url in USED_ARTWORK:
    cover_art = url

    save_folder = "E:/Spotifyimages/"  # Specify the desired folder path here
    file_name = "artowork.jpg"  # Specify the desired file name here
    # Combine the folder path and file name
    file_path = save_folder + f"{count}" +file_name
    urllib.request.urlretrieve(cover_art, file_path)
    count+=1

    print("Artwork saved successfully.")


