class Playlist:
    def __init__(self, name):
        self.songs = name

    def __len__(self):
        return len(self.songs)  # Corrected from self.name to self.songs

    def __getitem__(self, index):
        return self.songs[index]  # Corrected from self.songs(index) to self.songs[index]

# Using the class
p = Playlist(["Hello", "Shape of You", "Blinding Lights"])
print(len(p))
print(p[1])

class Playlist:
  def __init__(self, name):
    self.name = name
    self.songs=[]
  def add_song(self, song_title):
    self.songs.append(song_title)
    
  def __len__(self):
    return len(self.songs)
  def __str__(self):
    return f"Playlist: '{self.name}' with {len(self)} songs"
# --- Example Usage ---
my_playlist = Playlist("Workout Jams")
print(my_playlist) # Output: Playlist: 'Workout Jams' with 0 songs.

# Check the length before adding songs
print(f"Initial Length: {len(my_playlist)}")

# Add songs to the playlist
my_playlist.add_song("Eye of the Tiger")
my_playlist.add_song("Thunderstruck")
my_playlist.add_song("Stronger")

print(f"\nAfter adding songs: {my_playlist}")
print(f'My plalist songs: {my_playlist.songs}')
print(f"Final Length: {len(my_playlist)}") #Output: Final Length : 3
