# AI Recommendation Logic - CineMatch

A content-based movie recommendation engine built in Python for DecodeLabs AI Industrial Training (Project 3, Batch 2026).

The program takes the user's interests (or a movie they like), matches them against item attributes using similarity logic, and displays ranked recommendations with a match score.

## Features

- **Recommend by interests:** the user enters tags such as `sci-fi, action` and gets the best-matching movies.
- **Find similar movies:** the user names a movie they like and gets the most similar ones (item-to-item recommendation).
- **Similarity score:** every result shows a match percentage and the tags that caused the match.
- **Input validation:** unknown interests and unknown movie names are handled gracefully.
- **Continuous menu loop** until the user chooses Exit.

## How It Works

Each movie is described by a set of tags (genres and themes). Two similarity measures compare tag sets:

- **Jaccard similarity:** shared tags divided by total unique tags.
- **Cosine similarity:** shared tags divided by the geometric mean of the set sizes.

The final score is the average of the two. Movies are ranked by score and the top 5 are shown.

## Requirements

- Python 3.8+
- No external libraries needed

## Run It

```
python recommender.py
```

## Example

```
1. Recommend by my interests
Enter your interests (comma separated): sci-fi, action

Recommended for you:
1. The Matrix  (74% match)
   Because of: action, sci-fi
2. Inception  (60% match)
   Because of: action, sci-fi
```

## Key Skills Practiced

- Logic building
- Pattern matching
- Recommendation concepts (content-based filtering, similarity scores)

## Future Improvements

- Let users rate movies and learn from their ratings
- Load the catalogue from a CSV or database
- Add collaborative filtering based on multiple users

