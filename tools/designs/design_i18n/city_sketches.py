"""City Sketches: the city's name in each language (coordinates are the same everywhere)."""
from design_i18n import make
from design_i18n._places import N

T = make([(k,) + v for k, v in N.items() if k in {
    "New York", "Paris", "Amsterdam", "Barcelona", "Kyoto", "Edinburgh", "Charleston", "Venice", "Rio de Janeiro", "Savannah", "Chicago", "Sydney",
    "Istanbul", "Philadelphia", "Havana", "Prague", "Austin", "Washington, DC", "Rome", "Miami", "New Orleans", "London", "Los Angeles", "San Francisco",
    "Denver", "Boston", "Lisbon", "Seattle", "Nashville", "Atlanta"}])
_S = {"new-york": "New York", "paris": "Paris", "amsterdam": "Amsterdam", "barcelona": "Barcelona", "kyoto": "Kyoto", "edinburgh": "Edinburgh",
      "charleston": "Charleston", "venice": "Venice", "rio": "Rio de Janeiro", "savannah": "Savannah", "chicago": "Chicago", "sydney": "Sydney",
      "istanbul": "Istanbul", "philadelphia": "Philadelphia", "havana": "Havana", "prague": "Prague", "austin": "Austin", "washington-dc": "Washington, DC",
      "rome": "Rome", "miami": "Miami", "new-orleans": "New Orleans", "london": "London", "los-angeles": "Los Angeles", "san-francisco": "San Francisco",
      "denver": "Denver", "boston": "Boston", "lisbon": "Lisbon", "seattle": "Seattle", "nashville": "Nashville", "atlanta": "Atlanta"}
TITLE = {k: [v] for k, v in _S.items()}
