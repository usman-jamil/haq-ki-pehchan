"""Chapter 1 route puzzle: city data, distances and checks.

Run: python3 tools/ch1_route.py
Checks fact-check rows for chapter 1 (distances, route counts, answers).
"""
import itertools
import math

# Approximate city-centre coordinates (latitude, longitude), degrees.
# Source: English Wikipedia city articles, coordinates line (read 2026-12-13),
# rounded to 2 decimals. See notes/fact-check.md row F32.
CITIES = {
    "Lahore": (31.55, 74.34),
    "Islamabad": (33.69, 73.06),
    "Peshawar": (34.01, 71.57),
    "Quetta": (30.20, 67.02),
    "Gwadar": (25.13, 62.32),
    "Karachi": (24.86, 67.01),
    "Sukkur": (27.71, 68.85),
    "Multan": (30.20, 71.47),
}
HOME = "Lahore"
TARGET = 3400          # "find a route shorter than this"
FRIEND_CLAIM = 3500    # "my route is under this"
FRIENDS_ROUTE = ["Lahore", "Multan", "Sukkur", "Karachi", "Gwadar",
                 "Quetta", "Islamabad", "Peshawar"]


def straight_line_km(a, b):
    """Great-circle distance, rounded to the nearest 10 km."""
    (la1, lo1), (la2, lo2) = [(math.radians(x), math.radians(y))
                              for x, y in (CITIES[a], CITIES[b])]
    h = (math.sin((la2 - la1) / 2) ** 2
         + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2)
    return round(2 * 6371 * math.asin(math.sqrt(h)) / 10) * 10


def length(route):
    return sum(straight_line_km(route[i], route[(i + 1) % len(route)])
               for i in range(len(route)))


def all_routes():
    """Every route from HOME, counting a route and its reverse once."""
    others = [c for c in CITIES if c != HOME]
    for p in itertools.permutations(others):
        if p[0] < p[-1]:
            yield [HOME, *p]


if __name__ == "__main__":
    routes = sorted((length(r), r) for r in all_routes())
    under = [(l, r) for l, r in routes if l < TARGET]
    print("routes:", len(routes))
    print("shortest:", routes[0])
    print("under", TARGET, ":", under)
    print("friend's route:", length(FRIENDS_ROUTE))
    assert len(routes) == math.factorial(len(CITIES) - 1) // 2 == 2520
    assert len(under) == 1 and under[0] == routes[0]
    assert length(FRIENDS_ROUTE) < FRIEND_CLAIM
    assert length(FRIENDS_ROUTE) > routes[0][0]
    print("OK")
