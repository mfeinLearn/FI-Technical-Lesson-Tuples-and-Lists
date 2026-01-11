**Task 1: Data Preparation**

- Define a list named user_data to store user listening histories.

- Each element of user_data will be a tuple containing two elements:

  - Genre (string) - represents the music genre the user listened to most during the week

  - List of artists (list of strings) - contains the names of artists the user listened to during the week

- Populate user_data with sample data manually (provided below) or create it dynamically using loops (not covered in this lesson)

```
# Sample user data (replace with your own data creation)
user_data = [
    ("Rock", ["Metallica", "Guns N' Roses", "AC/DC"]),
    ("Pop", ["Taylor Swift", "Ed Sheeran", "BTS"]),
    ("Hip Hop", ["Drake", "Kendrick Lamar", "J. Cole"]),
    ("Rock", ["Led Zeppelin", "Pink Floyd", "The Who"]),
    ("Pop", ["Ariana Grande", "The Weeknd", "Olivia Rodrigo"]),
]
```

**Task 2: Finding the Most Popular Genre**  
Iterate through the user_data list.  
For each user's listening history (represented by a tuple):

- Extract the genre from the tuple. You can access elements by position within the tuple (0-based indexing).

- Use a dictionary to keep track of genre frequencies. Create an empty dictionary named genre_counts genre_counts. Inside the loop, for each genre encountered:

- Check if the genre already exists as a key in the genre_counts dictionary. Use the in operator.

  - If it exists: Increment the count for that genre by 1 using genre_counts[genre] +=1

  - If it doesn't exist: Add a new key-value pair to the dictionary using genre_counts[genre] =1. This sets the initial count to 1.

After iterating through all users, identify the genre with the highest count in the genre_counts dictionary.

- Use the max function to find the key (genre) with the maximum value (count).

- The key argument of max specifies a function to use for comparison. Here, we use genre_counts.get to retrieve the value (count) associated with each genre.

**Task 3: Finding Users Who Listen to a Specific Artist**  
Define a variable target_artist with the name of the artist you want to find.  
Iterate through the user_data list.  
For each user's listening history (represented by a tuple):

- Extract the list of artists from the tuple. You can access elements by position within the tuple.

- Use the in operator to check if target_artist is present in the list of artists.

- If found, store the user's index (position in the user_data list) in a separate list. Use enumerate to iterate with an index and append the index to a list named users_listening if the artist is found.

**Remember**

- Ensure proper indentation for your code blocks.

- Use meaningful variable names to improve code readability.
