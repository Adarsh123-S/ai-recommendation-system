"""AI Recommendation Logic - DecodeLabs AI Project 3

A content-based movie recommender.
- Takes user input (interests / a movie they like)
- Matches preferences using similarity logic (Jaccard and cosine similarity)
- Displays the top recommended items with a match score
"""

import math

# ---------------------------------------------------------------
# Item catalogue: each movie is described by a set of tags
# ---------------------------------------------------------------
MOVIES = {
    "Inception": {"sci-fi", "thriller", "mystery", "action"},
    "The Dark Knight": {"action", "crime", "thriller", "superhero"},
    "Interstellar": {"sci-fi", "drama", "space", "adventure"},
    "The Matrix": {"sci-fi", "action", "cyberpunk"},
    "Avengers: Endgame": {"superhero", "action", "adventure", "sci-fi"},
    "Toy Story": {"animation", "comedy", "family", "adventure"},
    "Finding Nemo": {"animation", "family", "adventure", "comedy"},
    "The Lion King": {"animation", "family", "drama", "musical"},
    "3 Idiots": {"comedy", "drama", "college", "friendship"},
    "Dangal": {"drama", "sports", "family", "biography"},
    "Lagaan": {"drama", "sports", "historical", "musical"},
    "Zindagi Na Milegi Dobara": {"comedy", "drama", "friendship", "adventure"},
    "Gully Boy": {"drama", "music", "musical", "biography"},
    "Sherlock Holmes": {"mystery", "crime", "thriller", "adventure"},
    "Knives Out": {"mystery", "crime", "comedy", "thriller"},
    "The Conjuring": {"horror", "mystery", "thriller"},
    "A Quiet Place": {"horror", "thriller", "sci-fi"},
    "La La Land": {"musical", "romance", "drama", "music"},
    "The Notebook": {"romance", "drama"},
    "Mission: Impossible": {"action", "thriller", "spy", "adventure"},
    "Iron Man": {"superhero", "action", "sci-fi", "comedy"},
    "Wall-E": {"animation", "sci-fi", "family", "romance"},
}

ALL_TAGS = sorted(set().union(*MOVIES.values()))


# ---------------------------------------------------------------
# Similarity functions
# ---------------------------------------------------------------
def jaccard_similarity(a, b):
    """Overlap divided by total unique tags (0 to 1)."""
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def cosine_similarity(a, b):
    """Cosine similarity of two tag sets treated as binary vectors."""
    if not a or not b:
        return 0.0
    return len(a & b) / (math.sqrt(len(a)) * math.sqrt(len(b)))


def similarity(a, b):
    """Final score: average of Jaccard and cosine similarity."""
    return (jaccard_similarity(a, b) + cosine_similarity(a, b)) / 2


# ---------------------------------------------------------------
# Recommendation logic
# ---------------------------------------------------------------
def recommend_by_interests(interests, top_n=5):
    """Rank movies by similarity to the user's chosen interests."""
    scored = []
    for title, tags in MOVIES.items():
        score = similarity(interests, tags)
        if score > 0:
            scored.append((title, score, interests & tags))
    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[:top_n]


def recommend_similar_to(movie, top_n=5):
    """Item-to-item recommendation: movies most similar to a liked movie."""
    base_tags = MOVIES[movie]
    scored = []
    for title, tags in MOVIES.items():
        if title == movie:
            continue
        score = similarity(base_tags, tags)
        if score > 0:
            scored.append((title, score, base_tags & tags))
    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[:top_n]


def show_recommendations(results):
    if not results:
        print("\nSorry, no matching recommendations. Try different interests.")
        return
    print("\nRecommended for you:")
    print("-" * 60)
    for rank, (title, score, shared) in enumerate(results, start=1):
        print(f"{rank}. {title}  ({score * 100:.0f}% match)")
        print(f"   Because of: {', '.join(sorted(shared))}")
    print("-" * 60)


# ---------------------------------------------------------------
# Helpers for user input
# ---------------------------------------------------------------
def find_movie(name):
    """Case-insensitive movie lookup."""
    name = name.strip().lower()
    for title in MOVIES:
        if title.lower() == name:
            return title
    matches = [t for t in MOVIES if name and name in t.lower()]
    return matches[0] if len(matches) == 1 else None


def menu_interests():
    print("\nAvailable interests:")
    print(", ".join(ALL_TAGS))
    raw = input("\nEnter your interests (comma separated): ")
    chosen = {tag.strip().lower() for tag in raw.split(",") if tag.strip()}
    valid = chosen & set(ALL_TAGS)
    unknown = chosen - set(ALL_TAGS)
    if unknown:
        print(f"Ignoring unknown interests: {', '.join(sorted(unknown))}")
    if not valid:
        print("Please enter at least one valid interest.")
        return
    show_recommendations(recommend_by_interests(valid))


def menu_similar():
    print("\nMovies in our catalogue:")
    for title in sorted(MOVIES):
        print(f"  - {title}")
    name = input("\nWhich movie did you like? ")
    movie = find_movie(name)
    if movie is None:
        print("Movie not found. Please type the name as listed.")
        return
    print(f"\nBecause you liked {movie}:")
    show_recommendations(recommend_similar_to(movie))


def main():
    print("=" * 60)
    print("  CineMatch - AI Movie Recommendation Engine")
    print("=" * 60)

    # Continuous loop until the user exits
    while True:
        print("\n1. Recommend by my interests")
        print("2. Find movies similar to one I like")
        print("3. Exit")
        try:
            choice = input("Choose an option (1-3): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if choice == "1":
            menu_interests()
        elif choice == "2":
            menu_similar()
        elif choice == "3":
            print("Thanks for using CineMatch. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
