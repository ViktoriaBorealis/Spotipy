# -*- coding: utf-8 -*-
"""
Created on Fri Jun 30 21:55:27 2023

@author: teodo
"""
from dotenv import load_dotenv
import os


load_dotenv()
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import json

try:
    with open("Downloadedpngs.json", "r") as f:
        USED_ARTWORK = json.load(f)
        print("File: Found")
        print(USED_ARTWORK)
except FileNotFoundError:
    USED_ARTWORK=[]



# Set up authentication with a specific redirect URI
scope = "playlist-read-private"
redirect_uri = 'http://localhost:8080/callback'

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope, redirect_uri=redirect_uri))

DenMagiskeMann_id='spotify:playlist:4oFaUmQT17ZC0MsPaSNeh5'

# Retrieve playlist tracks

results = sp.playlist_tracks(DenMagiskeMann_id)
count=0
# Iterate through tracks
while True:
    for item in results['items']:
        count+=1
        track = item['track']
        #print(track['name'], '-', track['artists'][0]['name'])
        #Works with track['name']
        Pieacce_of_attention=track['album']['images'][0]['url']
        if Pieacce_of_attention in USED_ARTWORK:
            pass
        else:
            USED_ARTWORK.append(Pieacce_of_attention)
            print("New song")

    if results['next']:
        results = sp.next(results)
    else:
        break
print(count)
#print(USED_ARTWORK)

Empty_list=[]
try:
    with open("Downloadedpngs.json", "w") as f:
            json.dump(USED_ARTWORK, f)
except:
    pass


