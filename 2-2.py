# class definition
class Song:
   def __init__(self,Performer,Title,Album,Year):
      self.Performer = Performer
      self.Title = Title
      self.Album = Album
      self.Year = Year
   def __str__(self):
     return (
            f"Performer: {self.Performer}\n"
            f"Title:     {self.Title}\n"
            f"Album:     {self.Album}\n"
            f"Year:      {self.Year}\n"
        )
     

# object creation
song1 = Song(
    "Ed Sheeran",
    "Hearts Don't Break Around Here",
    "Divide",
    2017
)

song2 = Song(
    "Queen",
    "Bohemian Rhapsody",
    "A Night at the Opera",
    1975
)

# object usage
print(song1)
print(song2)