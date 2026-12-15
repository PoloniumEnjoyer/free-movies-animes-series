import requests
from config import key

title = input("Enter a movie(please write the exact name of the movie):- ").strip()
url = f"http://www.omdbapi.com/?apikey={key}&t={title}"

response = requests.get(url)
data = response.json()

imdbID = data["imdbID"]
type = data["Type"]

if type == "movie":

    embedURL = f"https://vidsrc.mov/embed/movie/{imdbID}"

elif type == "series":

    seasonNo = input("Enter the season no:- ")
    episodeNo = input("Enter the episode no:- ")
    embedURL = f"https://vidsrc.mov/embed/tv/{imdbID}/{seasonNo}/{episodeNo}"
    
html = f'<iframe src="{embedURL}" width="800" height="450" allowfullscreen></iframe>'

with open("vid.html", "w") as f:

    f.write(html)
