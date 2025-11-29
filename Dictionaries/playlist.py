playlist = {
    "title": 'pantagonic bus',
    'authon': 'Steel',
    'songs' : [
        {'title' : 'song1', 'artist' : ['blue'], 'duration' : 2.25},
        {'title' : 'song2', 'artist' : ['kitty' , 'djcat'], 'duration' : 5.25},
        {'title' : 'song3', 'artist' : ['garfield'], 'duration' : 2}
    ]
}

totaldur = 0
for song in playlist['songs']:
    totaldur += song['duration']
print(totaldur)