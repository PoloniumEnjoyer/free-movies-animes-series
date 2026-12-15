# Free Movies, Animes & Series

A small Python script that takes a movie, anime or series name, looks up its
IMDb ID using the OMDb API, and creates a web page with the video
player embedded.

## ⚠️ Important notes

**1. Type the exact, correct name.**
The script only works if you type the correct, full name of the movie
or series. It does not fix spelling mistakes or guess partial titles.
For example, `Spider-Man: Brand New Day` works, but
`spiderman brand new day` gives "Movie not found!".

**2. The script creates an `.html` file; you must open it in a browser.**
The script does not play the video by itself. When it finishes, it
saves an `.html` file in the project folder. **Open that file in a web
browser** (double-click it) to watch the trailer.

## Requirements

- Python 3
- The `requests` library
- A free OMDb API key from https://www.omdbapi.com/apikey.aspx

## Setup

1. Clone this repository.
2. Install the dependency:
   ```
   pip install -r requirements.txt
   ```
3. Create a file named `config.py` in the project folder:
   ```python
   key = "your-omdb-key"
   ```

## Usage

1. Run the script:
   ```
   python main.py
   ```
2. Enter the exact title when asked. For a series, you will also be
   asked for the season and episode numbers.
3. Find the `.html` file the script created in the project folder and
   open it in your browser.

## Limitations

- Titles must be typed exactly right (see the note above).
- The trailer is loaded from a third-party embed site, so it may stop
  working or fail to load if that site changes or blocks embedding.
- Some episodes of a series may not be available.
