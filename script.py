# 1. Data Preparation

# Creating the data structure to store the user data.
# Define a list named user_data
# Each element is a tuple and contains two parts - genre and artists


user_data = [
    ("Rock", ["Metallica", "Guns N' Roses", "AC/DC"]),
    ("Pop", ["Taylor Swift", "Ed Sheeran", "BTS"]),
    ("Hip Hop", ["Drake", "Kendrick Lamar", "J. Cole"]),
    ("Rock", ["Led Zeppelin", "Pink Floyd", "The Who"]),
    ("Pop", ["Ariana Grande", "The Weeknd", "Olivia Rodrigo"]),
]

# 2. Finding the Most Popular Genre

# Use a dictionary named genre_counts to count occurrences of each genre.
# The max function allows you to print the most popular genre.

genre_counts = {}
for genre, _ in user_data:
  if genre in genre_counts:
    genre_counts[genre] += 1 
  else:
    genre_counts[genre] = 1 
  
most_popular_genre = max(genre_counts, key= genre_counts.get )
print("Most popular genre:", most_popular_genre)

# 3. Finding Users by Artist

# Define a variable named target)artist to search for users by artist.

target_artist = "BTS"
users_listening = []
for i, (_, artists) in enumerate(user_data):
  if target_artist in artists:
    users_listening.append(i)

if users_listening:
  print(f"Users. who listened to {target_artist}:", users_listening)
else:
  print(f"No users listened to {target_artist} this week.")