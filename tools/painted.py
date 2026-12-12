"""The painted designs made in December 2026 (ChatGPT artwork, picked by the owners on 6 Dec 2026).
Each is a raster picture, not an SVG: assets/art/<collection>/<slug>.webp (600 px) is what the site shows and what
the print sheet uses; the 1600 px originals are kept in the branch raw-assets (lhh-<code>.png).
catalog.py puts them first in their collections; the older designs stay behind "See more".
Each entry: (code, slug, title)."""

NEW = {
    "places": [
        ("PL-030", "new-york-poster", "New York"),
        ("PL-042", "statue-of-liberty-poster", "Statue of Liberty"),
        ("PL-019", "san-francisco-poster", "San Francisco"),
        ("PL-023", "nashville-poster", "Nashville"),
        ("PL-027", "yellowstone-poster", "Yellowstone"),
        ("PL-040", "las-vegas-poster", "Las Vegas"),
        ("PL-009", "chicago-poster", "Chicago"),
        ("PL-017", "grand-canyon-poster", "Grand Canyon"),
        ("PL-044", "washington-dc-poster", "Washington, DC"),
        ("PL-008", "new-orleans-poster", "New Orleans"),
        ("PL-033", "miami-beach-poster", "Miami Beach"),
        ("PL-006", "savannah-poster", "Savannah"),
        ("PL-050", "atlanta-poster", "Atlanta"),
        ("PL-026", "honolulu-poster", "Honolulu"),
        ("PL-011", "seattle-poster", "Seattle"),
        ("PL-018", "boston-poster", "Boston"),
        ("PL-014", "charleston-poster", "Charleston"),
        ("PL-043", "st-augustine-poster", "St. Augustine"),
        ("PL-037", "philadelphia-poster", "Philadelphia"),
        ("PL-016", "yosemite-poster", "Yosemite"),
        ("PL-052", "napa-valley-poster", "Napa Valley"),
        ("PL-051", "rocky-mountains-poster", "Rocky Mountain National Park"),
        ("PL-001", "big-sur-poster", "Big Sur"),
        ("PL-047", "florida-keys-poster", "Florida Keys"),
        ("PL-010", "key-west-poster", "Key West"),
        ("PL-049", "outer-banks-poster", "Outer Banks"),
        ("PL-053", "maine-coast-poster", "Maine Coast"),
        ("PL-054", "tybee-island-poster", "Tybee Island"),
        ("PL-002", "cape-cod-poster", "Cape Cod"),
        ("PL-048", "niagara-falls-poster", "Niagara Falls"),
        ("PL-045", "cape-canaveral-poster", "Cape Canaveral"),
        ("PL-046", "austin-poster", "Austin"),
        ("PL-031", "san-antonio-poster", "San Antonio"),
        ("PL-012", "santa-fe-poster", "Santa Fe"),
        ("PL-005", "sedona-poster", "Sedona"),
        ("PL-056", "arches-poster", "Arches"),
        ("PL-021", "monument-valley-poster", "Monument Valley"),
        ("PL-020", "memphis-poster", "Memphis"),
        ("PL-022", "lake-tahoe-poster", "Lake Tahoe"),
        ("PL-036", "glacier-poster", "Glacier National Park"),
        ("PL-013", "grand-teton-poster", "Grand Teton"),
        ("PL-007", "denali-poster", "Denali"),
        ("PL-055", "great-smoky-mountains-poster", "Great Smoky Mountains"),
        ("PL-028", "blue-ridge-poster", "Blue Ridge Parkway"),
        ("PL-039", "los-angeles-poster", "Los Angeles"),
        ("PL-041", "san-diego-poster", "San Diego"),
        ("PL-035", "portland-poster", "Portland"),
        ("PL-029", "maui-poster", "Maui"),
        ("PL-032", "st-louis-poster", "St. Louis"),
        ("PL-025", "brooklyn-poster", "Brooklyn"),
        ("PL-038", "annapolis-poster", "Annapolis"),
        ("PL-034", "badlands-poster", "Badlands"),
        ("PL-003", "zion-poster", "Zion"),
        ("PL-004", "acadia-poster", "Acadia"),
        ("PL-015", "crater-lake-poster", "Crater Lake"),
        ("PL-024", "everglades-poster", "Everglades"),
    ],
    "world": [
        ("WO-001", "paris-poster", "Paris"),
        ("WO-004", "santorini-poster", "Santorini"),
        ("WO-002", "japan-poster", "Japan"),
        ("WO-005", "kyoto-poster", "Kyoto"),
        ("WO-003", "rio-de-janeiro-poster", "Rio de Janeiro"),
        ("WO-023", "iceland-poster", "Iceland"),
        ("WO-008", "florence-poster", "Florence"),
        ("WO-013", "petra-poster", "Petra"),
        ("WO-014", "budapest-poster", "Budapest"),
        ("WO-009", "london-poster", "London"),
        ("WO-007", "machu-picchu-poster", "Machu Picchu"),
        ("WO-006", "venice-poster", "Venice"),
        ("WO-010", "amsterdam-poster", "Amsterdam"),
        ("WO-024", "quebec-city-poster", "Québec City"),
        ("WO-025", "edinburgh-poster", "Edinburgh"),
        ("WO-026", "ha-long-bay-poster", "Ha Long Bay"),
        ("WO-027", "rome-poster", "Rome"),
        ("WO-015", "marrakech-poster", "Marrakech"),
        ("WO-028", "swiss-alps-poster", "Swiss Alps"),
        ("WO-029", "bora-bora-poster", "Bora Bora"),
        ("WO-016", "sydney-poster", "Sydney"),
        ("WO-030", "cartagena-poster", "Cartagena"),
        ("WO-031", "cinque-terre-poster", "Cinque Terre"),
        ("WO-032", "hong-kong-poster", "Hong Kong"),
        ("WO-017", "berlin-poster", "Berlin"),
        ("WO-018", "chichen-itza-poster", "Chichén Itzá"),
        ("WO-011", "lisbon-poster", "Lisbon"),
        ("WO-033", "istanbul-poster", "Istanbul"),
        ("WO-034", "patagonia-poster", "Patagonia"),
        ("WO-035", "prague-poster", "Prague"),
        ("WO-036", "bangkok-poster", "Bangkok"),
        ("WO-037", "amalfi-coast-poster", "Amalfi Coast"),
        ("WO-038", "havana-poster", "Havana"),
        ("WO-039", "provence-poster", "Provence"),
        ("WO-040", "seoul-poster", "Seoul"),
        ("WO-019", "cairo-poster", "Cairo"),
        ("WO-041", "milford-sound-poster", "Milford Sound"),
        ("WO-042", "dublin-poster", "Dublin"),
        ("WO-043", "taj-mahal-poster", "Taj Mahal"),
        ("WO-044", "athens-poster", "Athens"),
        ("WO-045", "buenos-aires-poster", "Buenos Aires"),
        ("WO-020", "norway-poster", "Norway"),
        ("WO-021", "cape-town-poster", "Cape Town"),
        ("WO-046", "porto-poster", "Porto"),
        ("WO-047", "banff-poster", "Banff"),
        ("WO-012", "barcelona-poster", "Barcelona"),
        ("WO-022", "great-wall-poster", "Great Wall"),
        ("WO-048", "mykonos-poster", "Mykonos"),
        ("WO-049", "pisa-poster", "Pisa"),
        ("WO-050", "tokyo-poster", "Tokyo"),
        ("WO-051", "dubrovnik-poster", "Dubrovnik"),
        ("WO-052", "cancun-poster", "Cancún"),
        ("WO-053", "vienna-poster", "Vienna"),
        ("WO-054", "bali-poster", "Bali"),
        ("WO-055", "dubai-poster", "Dubai"),
        ("WO-056", "singapore-poster", "Singapore"),
    ],
    "americana": [
        ("AM-002", "county-fair-painted", "County Fair"),
        ("AM-003", "small-town-big-heart-painted", "Small Town, Big Heart"),
        ("AM-004", "drive-in-tonight-painted", "Drive-In Tonight"),
        ("AM-001", "land-of-the-free-painted", "Land of the Free"),
        ("AM-005", "down-on-the-farm-painted", "Down on the Farm"),
        ("AM-006", "root-beer-float-painted", "Root Beer Float"),
        ("AM-007", "pie-and-coffee-painted", "Pie & Coffee"),
        ("AM-008", "american-as-apple-pie-painted", "American as Apple Pie"),
        ("AM-009", "home-sweet-home-painted", "Home Sweet Home"),
        ("AM-010", "school-days-painted", "School Days"),
        ("AM-011", "take-me-out-to-the-ball-game-painted", "Take Me Out to the Ball Game"),
        ("AM-012", "the-mother-road-painted", "The Mother Road"),
        ("AM-013", "fourth-of-july-painted", "Fourth of July"),
        ("AM-014", "deep-dish-painted", "Deep Dish"),
        ("AM-015", "short-stack-painted", "Short Stack"),
        ("AM-016", "home-for-the-holidays-painted", "Home for the Holidays"),
        ("AM-017", "yall-come-back-now-painted", "Y'all Come Back Now"),
        ("AM-018", "smores-painted", "S'mores"),
        ("AM-019", "lemonade-stand-painted", "Lemonade Stand"),
        ("AM-020", "heartland-painted", "Heartland"),
        ("AM-021", "bald-eagle-painted", "Bald Eagle"),
        ("AM-022", "friday-night-football-painted", "Friday Night Football"),
        ("AM-023", "pass-the-gravy-painted", "Pass the Gravy"),
        ("AM-024", "wicked-good-painted", "Wicked Good"),
        ("AM-025", "sweet-tea-painted", "Sweet Tea"),
        ("AM-026", "hot-dog-painted", "Hot Dog!"),
        ("AM-027", "letters-from-home-painted", "Letters from Home"),
        ("AM-028", "bless-your-heart-painted", "Bless Your Heart"),
        ("AM-029", "low-and-slow-painted", "Low & Slow"),
        ("AM-030", "howdy-partner-painted", "Howdy, Partner"),
    ],
    "watercolor-cities": [
        ("CS-001", "london", "London"),
        ("CS-002", "new-york", "New York"),
        ("CS-003", "lisbon", "Lisbon"),
        ("CS-004", "kyoto", "Kyoto"),
        ("CS-005", "prague", "Prague"),
        ("CS-006", "chicago", "Chicago"),
        ("CS-007", "rome", "Rome"),
        ("CS-008", "washington-dc", "Washington, DC"),
        ("CS-009", "new-orleans", "New Orleans"),
        ("CS-010", "san-francisco", "San Francisco"),
        ("CS-011", "austin", "Austin"),
        ("CS-012", "savannah", "Savannah"),
        ("CS-013", "istanbul", "Istanbul"),
        ("CS-014", "nashville", "Nashville"),
        ("CS-015", "miami", "Miami"),
        ("CS-016", "philadelphia", "Philadelphia"),
        ("CS-017", "charleston", "Charleston"),
        ("CS-018", "boston", "Boston"),
        ("CS-019", "sydney", "Sydney"),
        ("CS-020", "venice", "Venice"),
        ("CS-021", "rio-de-janeiro", "Rio de Janeiro"),
        ("CS-022", "havana", "Havana"),
        ("CS-023", "atlanta", "Atlanta"),
        ("CS-024", "denver", "Denver"),
        ("CS-025", "seattle", "Seattle"),
        ("CS-026", "edinburgh", "Edinburgh"),
        ("CS-027", "amsterdam", "Amsterdam"),
        ("CS-028", "barcelona", "Barcelona"),
        ("CS-029", "los-angeles", "Los Angeles"),
        ("CS-030", "paris", "Paris"),
    ],
}


# 8 Dec 2026: the painted phrase designs (ChatGPT artwork with the words painted in, picked by the owners). The codes
# are the ones in the translation sheet (171 designs x 9 languages); each language version is its own picture,
# assets/art/<collection>/<slug>-<lang>.webp, added as it is approved. They go first in their collections and an older
# design with the same words gets " Classic" in its name.
PHRASES = {
    "wise-words": [
        ("WW-01", "grow-at-your-own-pace-painted", "Grow at Your Own Pace"),
        ("WW-02", "small-steps-count-painted", "Small Steps Count"),
        ("WW-03", "choose-joy-painted", "Choose Joy"),
        ("WW-04", "let-it-be-painted", "Let It Be"),
        ("WW-05", "bloom-where-you-are-painted", "Bloom Where You Are"),
        ("WW-06", "one-day-at-a-time-painted", "One Day at a Time"),
        ("WW-07", "progress-over-perfection-painted", "Progress Over Perfection"),
        ("WW-08", "stay-curious-painted", "Stay Curious"),
        ("WW-09", "be-here-now-painted", "Be Here Now"),
        ("WW-10", "make-room-for-joy-painted", "Make Room for Joy"),
        ("WW-11", "trust-the-timing-painted", "Trust the Timing"),
        ("WW-12", "begin-again-painted", "Begin Again"),
        ("WW-13", "keep-going-painted", "Keep Going"),
        ("WW-14", "give-yourself-grace-painted", "Give Yourself Grace"),
        ("WW-15", "find-the-good-painted", "Find the Good"),
        ("WW-16", "less-rush-more-life-painted", "Less Rush, More Life"),
        ("WW-17", "you-are-enough-painted", "You Are Enough"),
        ("WW-18", "be-a-little-kinder-painted", "Be a Little Kinder"),
        ("WW-19", "slow-is-still-forward-painted", "Slow Is Still Forward"),
        ("WW-20", "good-things-take-time-painted", "Good Things Take Time"),
        ("WW-21", "look-for-the-light-painted", "Look for the Light"),
        ("WW-22", "take-a-breath-painted", "Take a Breath"),
        ("WW-23", "there-is-still-time-painted", "There Is Still Time"),
        ("WW-24", "let-yourself-grow-painted", "Let Yourself Grow"),
        ("WW-25", "joy-lives-here-painted", "Joy Lives Here"),
        ("WW-26", "start-where-you-are-painted", "Start Where You Are"),
        ("WW-27", "better-together-painted", "Better Together"),
        ("WW-28", "this-too-shall-pass-painted", "This Too Shall Pass"),
        ("WW-29", "rest-is-productive-painted", "Rest Is Productive"),
        ("WW-30", "hope-takes-root-painted", "Hope Takes Root"),
    ],
    "home-notes": [
        ("HN-01", "home-sweet-home-painted", "Home Sweet Home"),
        ("HN-02", "welcome-home-painted", "Welcome Home"),
        ("HN-03", "shoes-off-please-painted", "Shoes Off, Please"),
        ("HN-04", "come-on-in-painted", "Come on In"),
        ("HN-05", "cozy-corner-painted", "Cozy Corner"),
        ("HN-06", "home-is-us-painted", "Home Is Us"),
        ("HN-07", "stay-awhile-painted", "Stay Awhile"),
        ("HN-08", "make-yourself-at-home-painted", "Make Yourself at Home"),
        ("HN-09", "love-lives-here-painted", "Love Lives Here"),
        ("HN-10", "gather-here-painted", "Gather Here"),
        ("HN-11", "sweet-dreams-painted", "Sweet Dreams"),
        ("HN-12", "our-happy-place-painted", "Our Happy Place"),
        ("HN-13", "good-to-be-home-painted", "Good to Be Home"),
        ("HN-14", "wash-your-hands-painted", "Wash Your Hands"),
        ("HN-15", "hugs-are-free-painted", "Hugs Are Free"),
        ("HN-16", "just-one-more-chapter-painted", "Just One More Chapter"),
        ("HN-17", "welcome-back-painted", "Welcome Back"),
        ("HN-18", "laundry-day-painted", "Laundry Day"),
        ("HN-19", "sweet-home-painted", "Sweet Home"),
        ("HN-20", "tea-for-two-painted", "Tea for Two"),
        ("HN-21", "quiet-time-painted", "Quiet Time"),
        ("HN-22", "fresh-sheets-painted", "Fresh Sheets"),
        ("HN-23", "this-is-our-nest-painted", "This Is Our Nest"),
        ("HN-24", "you-belong-here-painted", "You Belong Here"),
        ("HN-25", "slow-mornings-painted", "Slow Mornings"),
        ("HN-26", "keys-go-here-painted", "Keys Go Here"),
        ("HN-27", "a-little-messy-painted", "A Little Messy"),
        ("HN-28", "dinner-is-ready-painted", "Dinner Is Ready"),
        ("HN-29", "light-the-candles-painted", "Light the Candles"),
        ("HN-30", "see-you-soon-painted", "See You Soon"),
    ],
    "christmas": [
        ("XM-01", "merry-christmas-painted", "Merry Christmas"),
        ("XM-02", "santas-workshop-painted", "Santa's Workshop"),
        ("XM-03", "joy-to-the-world-painted", "Joy to the World"),
        ("XM-04", "silent-night-painted", "Silent Night"),
        ("XM-05", "let-it-snow-painted", "Let It Snow"),
        ("XM-06", "holly-jolly-painted", "Holly Jolly"),
        ("XM-07", "noel-painted", "Noel"),
        ("XM-08", "jingle-bells-painted", "Jingle Bells"),
        ("XM-09", "christmas-magic-painted", "Christmas Magic"),
        ("XM-10", "peace-on-earth-painted", "Peace on Earth"),
        ("XM-11", "dear-santa-painted", "Dear Santa"),
        ("XM-12", "all-is-bright-painted", "All Is Bright"),
        ("XM-13", "seasons-greetings-painted", "Season's Greetings"),
        ("XM-14", "meet-me-under-the-mistletoe-painted", "Meet Me Under the Mistletoe"),
        ("XM-15", "believe-painted", "Believe"),
        ("XM-16", "christmas-eve-painted", "Christmas Eve"),
        ("XM-17", "nice-list-painted", "Nice List"),
        ("XM-18", "naughty-list-painted", "Naughty List"),
        ("XM-19", "tree-farm-painted", "Tree Farm"),
        ("XM-20", "fa-la-la-painted", "Fa La La"),
        ("XM-21", "merry-and-bright-painted", "Merry and Bright"),
        ("XM-22", "north-pole-painted", "North Pole"),
        ("XM-23", "warm-wishes-painted", "Warm Wishes"),
        ("XM-24", "the-nutcracker-painted", "The Nutcracker"),
        ("XM-25", "christmas-cookies-painted", "Christmas Cookies"),
        ("XM-26", "oh-christmas-tree-painted", "Oh Christmas Tree"),
        ("XM-27", "home-for-christmas-painted", "Home for Christmas"),
        ("XM-28", "reindeer-games-painted", "Reindeer Games"),
        ("XM-29", "sweet-christmas-painted", "Sweet Christmas"),
        ("XM-30", "comfort-and-joy-painted", "Comfort and Joy"),
        ("XM-31", "a-child-is-born-painted", "A Child Is Born"),
        ("XM-32", "christmas-morning-painted", "Christmas Morning"),
    ],
    "fall": [
        ("FA-01", "hello-fall-painted", "Hello Fall"),
        ("FA-02", "pumpkin-season-painted", "Pumpkin Season"),
        ("FA-03", "sweater-weather-painted", "Sweater Weather"),
        ("FA-04", "apple-picking-painted", "Apple Picking"),
        ("FA-05", "autumn-leaves-painted", "Autumn Leaves"),
        ("FA-06", "cozy-days-painted", "Cozy Days"),
        ("FA-07", "cider-time-painted", "Cider Time"),
        ("FA-08", "harvest-moon-painted", "Harvest Moon"),
        ("FA-09", "fall-in-love-painted", "Fall in Love"),
        ("FA-10", "pumpkin-spice-painted", "Pumpkin Spice"),
        ("FA-11", "into-the-woods-painted", "Into the Woods"),
        ("FA-12", "hayride-painted", "Hayride"),
        ("FA-13", "thankful-painted", "Thankful"),
        ("FA-14", "bonfire-nights-painted", "Bonfire Nights"),
        ("FA-15", "autumn-skies-painted", "Autumn Skies"),
        ("FA-16", "a-crisp-morning-painted", "A Crisp Morning"),
        ("FA-17", "falling-for-books-painted", "Falling for Books"),
        ("FA-18", "leaf-peeper-painted", "Leaf Peeper"),
        ("FA-19", "farm-fresh-painted", "Farm Fresh"),
        ("FA-20", "pie-season-painted", "Pie Season"),
        ("FA-21", "woodland-walks-painted", "Woodland Walks"),
        ("FA-22", "golden-hour-painted", "Golden Hour"),
        ("FA-23", "gather-together-painted", "Gather Together"),
        ("FA-24", "pick-of-the-patch-painted", "Pick of the Patch"),
        ("FA-25", "acorn-season-painted", "Acorn Season"),
        ("FA-26", "fall-road-trip-painted", "Fall Road Trip"),
        ("FA-27", "rainy-days-painted", "Rainy Days"),
        ("FA-28", "home-for-fall-painted", "Home for Fall"),
        ("FA-29", "wild-mushrooms-painted", "Wild Mushrooms"),
        ("FA-30", "rustle-and-crunch-painted", "Rustle and Crunch"),
        ("FA-31", "grateful-hearts-painted", "Grateful Hearts"),
        ("FA-32", "autumn-glow-painted", "Autumn Glow"),
    ],
    "kitchen-words": [
        ("KW-01", "made-from-scratch-painted", "Made from Scratch"),
        ("KW-02", "just-a-pinch-painted", "Just a Pinch"),
        ("KW-03", "rise-and-shine-painted", "Rise and Shine"),
        ("KW-04", "squeeze-the-day-painted", "Squeeze the Day"),
        ("KW-05", "butter-together-painted", "Butter Together"),
    ],
    "furry-friends": [
        ("FF-01", "personal-space-painted", "Personal Space?"),
        ("FF-02", "walk-time-painted", "Walk Time"),
        ("FF-03", "purr-more-painted", "Purr More"),
        ("FF-04", "fetch-expert-painted", "Fetch Expert"),
        ("FF-05", "nap-buddies-painted", "Nap Buddies"),
    ],
    "bumper-stickers": [
        ("BS-01", "take-the-scenic-route-painted", "Take the Scenic Route"),
        ("BS-02", "running-on-coffee-painted", "Running on Coffee"),
        ("BS-03", "keep-it-weird-painted", "Keep It Weird"),
        ("BS-04", "adventure-awaits-painted", "Adventure Awaits"),
        ("BS-05", "go-with-the-flow-painted", "Go with the Flow"),
    ],
    "summer": [
        ("SU-01", "endless-summer-painted", "Endless Summer"),
        ("SU-02", "pool-day-painted", "Pool Day"),
        ("SU-03", "slice-of-summer-painted", "Slice of Summer"),
        ("SU-04", "beach-please-painted", "Beach Please"),
        ("SU-05", "sunshine-state-of-mind-painted", "Sunshine State of Mind"),
    ],
    "halloween": [
        ("HW-01", "trick-or-treat-painted", "Trick or Treat"),
        ("HW-02", "happy-halloween-painted", "Happy Halloween"),
        ("HW-03", "boo-crew-painted", "Boo Crew"),
        ("HW-04", "witching-hour-painted", "Witching Hour"),
        ("HW-05", "candy-inspector-painted", "Candy Inspector"),
        # made for Horror Classics, moved here (Thiago, 8 Dec 2026: "Horror Classics has nothing to do with these")
        ("HR-01", "lights-out-painted", "Lights Out"),
        ("HR-02", "behind-you-painted", "Behind You"),
        ("HR-03", "midnight-painted", "Midnight"),
        ("HR-04", "do-not-enter-painted", "Do Not Enter"),
        ("HR-05", "stay-awake-painted", "Stay Awake"),
    ],
    "holidays": [
        ("HD-01", "happy-new-year-painted", "Happy New Year"),
        ("HD-02", "be-mine-painted", "Be Mine"),
        ("HD-03", "happy-easter-painted", "Happy Easter"),
        ("HD-04", "give-thanks-painted", "Give Thanks"),
        ("HD-05", "happy-fourth-painted", "Happy Fourth"),
    ],
    "birth-flowers": [
        ("BF-01", "january-carnation-painted", "January Carnation"),
        ("BF-02", "february-violet-painted", "February Violet"),
        ("BF-03", "march-daffodil-painted", "March Daffodil"),
        ("BF-04", "april-daisy-painted", "April Daisy"),
        ("BF-05", "may-lily-of-the-valley-painted", "May Lily of the Valley"),
        ("BF-06", "june-rose-painted", "June Rose"),
        ("BF-07", "july-larkspur-painted", "July Larkspur"),
        ("BF-08", "august-poppy-painted", "August Poppy"),
        ("BF-09", "september-aster-painted", "September Aster"),
        ("BF-10", "october-cosmos-painted", "October Cosmos"),
        ("BF-11", "november-chrysanthemum-painted", "November Chrysanthemum"),
        ("BF-12", "december-holly-painted", "December Holly"),
    ],
}
NEW.update(PHRASES)


def _slug(title):
    import re
    import unicodedata
    s = unicodedata.normalize("NFKD", title.replace("&", " and ")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s.replace("'", "").replace("’", "")).strip("-") + "-painted"


def _items(prefix, rows):
    """'001 Title; 002 Title' -> [(code, slug, title)]"""
    out = []
    for row in rows.split(";"):
        n, t = row.strip().split(" ", 1)
        out.append((f"{prefix}-{n}", _slug(t), t))
    return out


# 8 Dec 2026: the painted art collections (originals lhh-GM/MY/FT/SC-<n>.png in raw-assets, titles from lhh2-art.csv)
ART = {
    "great-masters": _items("GM", "001 Water Lilies; 002 The Great Wave; 003 Almond Blossom; 004 Red Fuji; 005 Sunflowers; "
        "006 The Goldfinch; 007 Snow Storm; 008 Irises; 009 The Japanese Footbridge; 010 The Sleeping Gypsy; 011 Strawberry Thief; "
        "012 Haystacks; 013 Blue Horse I; 014 The Tree of Life; 015 The Fighting Temeraire; 016 The Magpie; 017 The Starry Night; "
        "018 Café Terrace at Night; 019 The Little Street; 020 Plum Garden in Kameido; 021 Wheat Field with Cypresses; "
        "022 Impression, Sunrise; 023 The Bedroom; 024 View of Delft; 025 Birch Forest; 026 Several Circles; "
        "027 Wanderer above the Sea of Fog; 028 Poppy Field; 029 Sudden Shower; 030 Tiger in a Tropical Storm"),
    "mythology": _items("MY", "001 Pegasus; 002 The Phoenix; 003 Yggdrasil; 004 The Minotaur; 005 The Golden Fleece; "
        "006 Athena's Owl; 007 The Kraken; 008 The World Serpent; 009 The Labyrinth; 010 The Golden Apples; 011 Icarus; "
        "012 The Hydra; 013 The Selkie; 014 Anubis; 015 The Sun Boat; 016 The Sphinx; 017 The Jade Rabbit; 018 The Qilin; "
        "019 Kitsune; 020 Bifrost; 021 The Firebird; 022 The Griffin; 023 The Unicorn; 024 The Basilisk; 025 The Chimera; "
        "026 Cerberus; 027 The Lyre of Orpheus; 028 Pandora's Box; 029 Poseidon's Realm; 030 Mount Olympus"),
    "fairy-tales": _items("FT", "001 Cinderella; 002 Sleeping Beauty; 003 Snow White; 004 Rapunzel; 005 Little Red Riding Hood; "
        "006 Hansel and Gretel; 007 The Little Mermaid; 008 The Frog Prince; 009 The Ugly Duckling; 010 Beauty and the Beast; "
        "011 The Snow Queen; 012 The Princess and the Pea; 013 The Wild Swans; 014 Thumbelina; 015 The Nightingale; "
        "016 The Red Shoes; 017 The Twelve Dancing Princesses; 018 The Juniper Tree; 019 The Fisherman and His Wife; "
        "020 Rumpelstiltskin; 021 Puss in Boots; 022 The Golden Goose; 023 The Bremen Musicians; 024 The Seven Ravens; "
        "025 The Goose Girl; 026 The Elves and the Shoemaker; 027 The Magic Porridge Pot; 028 Jack and the Beanstalk; "
        "029 The Three Little Pigs; 030 The Emperor's New Clothes"),
    "storybook-classics": _items("SC", "001 Alice in Wonderland; 002 Through the Looking-Glass; 003 The Secret Garden; "
        "004 Treasure Island; 005 The Wonderful Wizard of Oz; 006 The Wind in the Willows; 007 Peter Pan; 008 The Jungle Book; "
        "009 Moby-Dick; 010 Little Women; 011 Pride and Prejudice; 012 Jane Eyre; 013 Wuthering Heights; "
        "014 Anne of Green Gables; 015 Black Beauty; 016 Heidi; 017 The Railway Children; 018 Twenty Thousand Leagues; "
        "019 Around the World in 80 Days; 020 The Time Machine; 021 Dracula; 022 Frankenstein; 023 Sherlock Holmes; "
        "024 The Call of the Wild; 025 White Fang; 026 The Odyssey; 027 Don Quixote; 028 A Little Princess; "
        "029 The Velveteen Rabbit; 030 The Adventures of Pinocchio"),
}

# 8 Dec 2026 (Thiago, option 1): the Heritage designs whose words read right go on now; the ones with an expression
# translated word for word into English wait for ChatGPT to paint them in the original language (tools/heritage_redo.md)
HERITAGE = {
    "mexico": _items("MX", "001 Día de Muertos; 002 ¡Viva México!; 003 La Chancla; 005 Talavera; 006 Tacos al Pastor; "
        "008 Sugar Skull; 009 Pan Dulce; 010 Café de Olla; 011 Salsa de Molcajete; 012 Jacarandas; 013 Monarch Butterfly; "
        "014 Avocado; 019 Guanajuato; 024 Jalisco; 026 Xochimilco; 027 Hummingbird"),
    "italia": _items("IT", "001 Limoncello; 002 Moka Pot; 003 Venice; 005 Burano; 006 Sunday Sauce; 007 Cannoli; 010 Caprese; "
        "011 Rome; 012 Pizza Margherita; 013 Tuscany; 016 Tiramisu; 017 Italian Herbs; 018 Gelato; 023 Sicily; 024 Basil; "
        "027 Naples; 028 Espresso"),
    "brasil": _items("BR", "001 Saudade; 002 Cafuné; 003 Copacabana; 004 Pão de Queijo; 005 Brigadeiro; 006 Coxinha; "
        "007 Bonfim; 008 Açaí Bowl; 012 Guaraná; 013 Festa Junina; 022 Mandacaru; 025 Jabuticaba"),
    "japan": _items("JP", "001 Kyoto; 002 Miyajima; 004 Ramen; 006 Onsen; 009 Mount Fuji; 010 Red-Crowned Crane; 012 Osechi; "
        "013 Koi; 015 Sento; 016 Japanese White-Eye; 017 Kotatsu; 020 Onigiri; 021 Matcha; 022 Daruma; 023 Wabi-sabi; "
        "025 Kawaii; 028 Ocean Waves; 029 Mochi"),
    "korea": _items("KR", "002 Bibimbap; 005 Jeong; 006 Tteokbokki; 007 Tiger & Magpie; 008 Hanbok; 009 Gyeongbokgung; "
        "010 Chuseok; 011 Haenyeo; 012 Kimchi Jjigae; 014 Hotteok; 015 Jangdokdae; 016 Rose of Sharon; 017 Tteokguk; "
        "019 Namsan; 020 Bungeoppang; 021 Pojangmacha; 022 Samgyeopsal; 023 Ramyeon; 024 Kimchi; 025 Jeju Tangerines; "
        "027 Boseong; 029 Jjimjilbang; 030 Yut Nori"),
    "ireland": _items("IE", "003 May the Road Rise to Meet You; 004 The Kettle's On; 005 The Claddagh; 006 Mammy; "
        "007 It'll Be Grand; 008 Cliffs of Moher; 009 Brown Bread & Tea; 010 Granny's Kitchen; 011 Irish Traffic Jam; "
        "012 It's Baltic!; 013 Ireland; 014 Galway; 015 St. Patrick's Day; 016 Irish Robin; 017 Shamrock; 018 The Full Irish; "
        "019 Music & Merriment; 020 Irish Harp; 023 Samhain; 024 Connemara; 025 Giant's Causeway; 026 Glendalough; "
        "027 Atlantic Puffin; 028 Aran Islands; 029 A Grand Drying Day; 030 The Bog Road"),
    "puerto-rico": _items("PR", "001 Coquí; 002 Old San Juan; 004 Wepa!; 005 El Morro; 006 Boricua; 007 Flamboyán; "
        "008 Arroz con Gandules; 009 Pasteles; 010 Coquito; 012 Mofongo; 013 Vejigante; 014 Café Colao; 017 Parranda; "
        "018 Capicú!; 019 El Yunque; 020 Bioluminescent Bay; 024 Piraguas; 025 Tostones; 027 Piñones; 029 Quesitos; "
        "030 Tembleque"),
    "philippines": _items("PH", "002 Adobo; 003 Halo-Halo; 005 Balikbayan Box; 008 Sinigang; 009 Lumpia; 010 Pancit; "
        "011 Lechon; 014 Butterflies; 021 Taho!; 022 Ube; 023 Simbang Gabi; 024 Sari-Sari Store; 026 Gigil!; 027 Banaue; "
        "028 El Nido; 029 Philippine Tarsier; 030 Mabuhay!"),
    "india": _items("IN", "001 Happy Diwali; 002 Masala Dabba; 004 Chai?; 007 Taj Mahal; 008 Kerala; 009 Three Whistles; "
        "011 Indian Peacock; 014 Jalebi; 015 Filter Kaapi; 016 Dosa; 018 Happy Holi!; 021 Jugaad; 022 Samosa; 023 Biryani; "
        "024 Rakhi; 025 Mango Season; 026 Monsoon; 027 Namaste; 028 Howzat!; 029 Jaipur; 030 Nani's Kitchen"),
    "greece": _items("GR", "001 Ftou, Ftou!; 003 Santorini; 004 Philotimo; 005 Spanakopita; 008 Greek Coffee; 012 Athens; "
        "014 Kefi; 015 Loukoumades; 016 Greek Salad; 019 Opa!; 021 Mykonos; 025 Frappé; 026 Summer; 027 Meteora; "
        "028 Avgolemono; 030 Souvlaki"),
    "france": _items("FR", "001 Baguette; 002 Café Crème; 006 Oh Là Là!; 009 Cocorico!; 011 Mont-Saint-Michel; "
        "014 Galette des Rois; 018 Macarons; 020 Bastille Day; 021 Madeleine; 024 Loire Valley; 025 Crêpes"),
}
# 12 Dec 2026 (Thiago): Sabores do Brasil, 30 painted Brazilian dishes by ChatGPT-Sabores (lhh-SB-<n>.png in raw-assets):
# the dish in Portuguese, a short line in English about it painted under the picture
FLAVORS = {
    "sabores-do-brasil": _items("SB", "01 Coxinha; 02 Pão de Queijo; 03 Pastel; 04 Empadinha; 05 Acarajé; 06 Tapioca; "
        "07 Bolinho de Aipim; 08 Queijo Coalho; 09 Cuscuz; 10 Biscoito de Polvilho; 11 Feijoada; 12 Churrasco; 13 Moqueca; "
        "14 Baião de Dois; 15 Feijão Tropeiro; 16 Bobó; 17 Escondidinho; 18 Galinhada; 19 Tacacá; 20 Frango com Quiabo; "
        "21 Brigadeiro; 22 Pudim; 23 Bolo de Cenoura; 24 Beijinho; 25 Quindim; 26 Paçoca; 27 Cocada; 28 Bolo de Rolo; "
        "29 Açaí; 30 Pamonha"),
    # 12 Dec 2026 (Thiago): the same for every Heritage country, the dish in its own language; ChatGPT-Sabores painted
    # the art (SXX-NN-arte.png) and Claude set the name, the line in English and the flower like Sabores do Brasil
    "sabores-de-mexico": _items("SMX", "01 Mole Poblano; 02 Chiles en Nogada; 03 Pozole; 04 Tamales; 05 Enchiladas; 06 Chilaquiles; 07 Tlayudas; "
        "08 Sopes; 09 Gorditas; 10 Quesadillas; 11 Huevos Rancheros; 12 Cochinita Pibil; 13 Birria; 14 Tostadas; "
        "15 Guacamole; 16 Esquites; 17 Carnitas; 18 Aguachile; 19 Tacos de Canasta; 20 Menudo; 21 Churros; "
        "22 Conchas; 23 Flan; 24 Arroz con Leche; 25 Pastel Tres Leches; 26 Pan de Muerto; 27 Horchata; "
        "28 Agua de Jamaica; 29 Champurrado; 30 Paletas"),
    "sapori-d-italia": _items("SIT", "01 Lasagne; 02 Risotto alla Milanese; 03 Carbonara; 04 Cacio e Pepe; 05 Amatriciana; "
        "06 Pesto alla Genovese; 07 Ossobuco; 08 Arancini; 09 Focaccia; 10 Bruschetta; 11 Parmigiana; 12 Gnocchi; "
        "13 Tortellini in Brodo; 14 Ravioli; 15 Polenta; 16 Saltimbocca; 17 Vitello Tonnato; "
        "18 Bistecca alla Fiorentina; 19 Supplì; 20 Panzanella; 21 Minestrone; 22 Panettone; 23 Panna Cotta; "
        "24 Sfogliatella; 25 Cantucci; 26 Zeppole; 27 Affogato; 28 Granita; 29 Torta della Nonna; 30 Bombolone"),
    "sabores-de-puerto-rico": _items("SPR", "01 Lechón Asado; 02 Pernil; 03 Alcapurrias; 04 Bacalaítos; 05 Pastelillos; 06 Empanadillas; "
        "07 Arroz Mamposteao; 08 Asopao; 09 Sancocho; 10 Pastelón; 11 Tripleta; 12 Jibarito; 13 Carne Guisada; "
        "14 Pollo Guisado; 15 Habichuelas Guisadas; 16 Arroz con Pollo; 17 Mallorcas; 18 Pan Sobao; "
        "19 Flan de Queso; 20 Arroz con Dulce; 21 Majarete; 22 Polvorones; 23 Besitos de Coco; 24 Limber; "
        "25 Morcilla; 26 Serenata de Bacalao; 27 Guineítos en Escabeche; 28 Yuca con Mojo; 29 Maví; 30 Sorullitos"),
    "lasang-pinoy": _items("SPH", "01 Kare-Kare; 02 Sisig; 03 Bulalo; 04 Tinola; 05 Arroz Caldo; 06 Champorado; 07 Bicol Express; "
        "08 Dinuguan; 09 Chicken Inasal; 10 Tapsilog; 11 Longganisa; 12 Tocino; 13 Bistek Tagalog; 14 Kaldereta; "
        "15 Mechado; 16 Pinakbet; 17 Laing; 18 Embutido; 19 Puto; 20 Bibingka; 21 Puto Bumbong; 22 Leche Flan; "
        "23 Turon; 24 Biko; 25 Ensaymada; 26 Pandesal; 27 Buko Pie; 28 Polvoron; 29 Sorbetes; "
        "30 Ginataang Bilo-Bilo"),
    "desi-swaad": _items("SIN", "01 Butter Chicken; 02 Chole Bhature; 03 Pani Puri; 04 Pav Bhaji; 05 Vada Pav; 06 Idli Sambar; "
        "07 Rajma Chawal; 08 Dal Makhani; 09 Palak Paneer; 10 Aloo Paratha; 11 Tandoori Chicken; 12 Rogan Josh; "
        "13 Dhokla; 14 Bhel Puri; 15 Pakora; 16 Malai Kofta; 17 Thali; 18 Khichdi; 19 Upma; 20 Poha; "
        "21 Gulab Jamun; 22 Rasgulla; 23 Kheer; 24 Gajar Halwa; 25 Barfi; 26 Ras Malai; 27 Mysore Pak; 28 Lassi; "
        "29 Meetha Paan; 30 Aam Ras"),
    "hanguk-ui-mat": _items("SKR", "01 Bulgogi; 02 Japchae; 03 Galbi; 04 Doenjang Jjigae; 05 Sundubu Jjigae; 06 Naengmyeon; 07 Samgyetang; "
        "08 Haemul Pajeon; 09 Dakgalbi; 10 Jjajangmyeon; 11 Jjamppong; 12 Yangnyeom Chikin; 13 Jokbal; 14 Bossam; "
        "15 Galbijjim; 16 Kimchi Bokkeumbap; 17 Gyeran-mari; 18 Mandu; 19 Kalguksu; 20 Sundae; 21 Eomuk; "
        "22 Dakkochi; 23 Gamjatang; 24 Miyeokguk; 25 Patbingsu; 26 Yakgwa; 27 Songpyeon; 28 Sikhye; 29 Gyeranppang; "
        "30 Banchan"),
    "nihon-no-aji": _items("SJP", "01 Sushi; 02 Tempura; 03 Tonkatsu; 04 Okonomiyaki; 05 Takoyaki; 06 Gyōza; 07 Udon; 08 Soba; 09 Yakitori; "
        "10 Karē Raisu; 11 Oyakodon; 12 Gyūdon; 13 Katsu Sando; 14 Tamagoyaki; 15 Miso Shiru; 16 Bentō; "
        "17 Sukiyaki; 18 Shabu-shabu; 19 Nikujaga; 20 Kaisendon; 21 Unadon; 22 Edamame; 23 Dorayaki; 24 Taiyaki; "
        "25 Dango; 26 Daifuku; 27 Melon Pan; 28 Purin; 29 Kakigōri; 30 Wagashi"),
    "saveurs-de-france": _items("SFR", "01 Croissant; 02 Pain au Chocolat; 03 Croque-Monsieur; 04 Quiche Lorraine; 05 Ratatouille; "
        "06 Bœuf Bourguignon; 07 Coq au Vin; 08 Bouillabaisse; 09 Soupe à l'Oignon; 10 Cassoulet; 11 Tartiflette; "
        "12 Raclette; 13 Steak Frites; 14 Moules-Frites; 15 Salade Niçoise; 16 Gratin Dauphinois; 17 Escargots; "
        "18 Blanquette de Veau; 19 Galette Bretonne; 20 Tarte Tatin; 21 Crème Brûlée; 22 Éclair; 23 Mille-Feuille; "
        "24 Paris-Brest; 25 Canelé; 26 Clafoutis; 27 Profiteroles; 28 Mousse au Chocolat; 29 Kouign-Amann; "
        "30 Chouquettes"),
    "gefseis-tis-elladas": _items("SGR", "01 Moussaka; 02 Pastitsio; 03 Gyros; 04 Dolmades; 05 Tzatziki; 06 Gemista; 07 Keftedes; 08 Kleftiko; "
        "09 Stifado; 10 Fasolada; 11 Gigantes; 12 Saganaki; 13 Tiropita; 14 Bougatsa; 15 Koulouri; 16 Kalamarakia; "
        "17 Htapodi sti Schara; 18 Fava; 19 Taramosalata; 20 Horta; 21 Kolokithokeftedes; 22 Briam; 23 Paidakia; "
        "24 Galaktoboureko; 25 Baklavas; 26 Kourabiedes; 27 Melomakarona; 28 Tsoureki; 29 Portokalopita; "
        "30 Yiaourti me Meli"),
    "blas-na-heireann": _items("SIE", "01 Irish Stew; 02 Colcannon; 03 Boxty; 04 Dublin Coddle; 05 Soda Bread; 06 Barmbrack; 07 Shepherd's Pie; "
        "08 Bacon and Cabbage; 09 Champ; 10 Seafood Chowder; 11 Fish and Chips; 12 Smoked Salmon; "
        "13 Galway Oysters; 14 Black Pudding; 15 Potato Farls; 16 Scones with Jam; 17 Apple Tart; 18 Porridge; "
        "19 Crubeens; 20 Beef and Stout Pie; 21 Spice Bag; 22 Chicken Fillet Roll; 23 Crisp Sandwich; "
        "24 Rhubarb Crumble; 25 Irish Coffee; 26 Bread and Butter Pudding; 27 Christmas Cake; 28 Gur Cake; "
        "29 Yellowman; 30 Dublin Bay Prawns"),
    "american-flavors": _items("SUS", "01 Apple Pie; 02 Mac and Cheese; 03 Buffalo Wings; 04 Clam Chowder; 05 Lobster Roll; 06 BBQ Brisket; "
        "07 Pulled Pork; 08 Fried Chicken; 09 Biscuits and Gravy; 10 Shrimp and Grits; 11 Gumbo; 12 Jambalaya; "
        "13 Cornbread; 14 Deep-Dish Pizza; 15 Philly Cheesesteak; 16 Hot Dog; 17 Cheeseburger; 18 Chili; "
        "19 Pancakes; 20 Pecan Pie; 21 Key Lime Pie; 22 Peach Cobbler; 23 S'mores; 24 Chocolate Chip Cookies; "
        "25 Banana Split; 26 Beignets; 27 Sweet Tea; 28 Lemonade; 29 Thanksgiving Turkey; 30 Corn Dog"),
}
NEW.update(ART)
NEW.update(HERITAGE)
NEW.update(FLAVORS)

# on the site now (owners, 6 Dec 2026: Heritage waited while they changed it; 8 Dec: Heritage and the art collections in)
ON_SITE = ("places", "world", "watercolor-cities", "americana") + tuple(PHRASES) + tuple(ART) + tuple(HERITAGE) + tuple(FLAVORS)

# where new and older designs mix ("a little of each", Thiago 8 Dec 2026); Places and World keep the new ones first
MIXED = tuple(PHRASES) + tuple(ART) + tuple(HERITAGE) + tuple(FLAVORS) + ("americana",)

# the older design of the same place keeps its page, behind "See more", with this word after its name
OLD_SUFFIX = {"places": " Retro", "world": " Retro", **{c: " Classic" for c in MIXED}}

WATERCOLOR = {
    "slug": "watercolor-cities", "name": "Watercolor Cities", "tag": "Soft watercolor sketches of favorite cities",
    "blurb": "Pen sketches washed in soft watercolor: the bridges, domes and old streets of the cities we love, on warm paper.",
    "titles": {s: t for _, s, t in NEW["watercolor-cities"]},
    "order": [s for _, s, _ in NEW["watercolor-cities"]],
}


def mix(new, old):
    """The two lists spread evenly through each other, starting with a new design (Thiago, 8 Dec 2026: in the
    seasonal and saying collections, "a little of each" instead of all the new ones first)."""
    out, i, j = [], 0, 0
    while i < len(new) or j < len(old):
        if j >= len(old) or (i < len(new) and (i + 0.5) / len(new) <= (j + 0.5) / len(old)):
            out.append(new[i])
            i += 1
        else:
            out.append(old[j])
            j += 1
    return out


def apply(collections):
    """Puts the new designs in each collection's archive order, with their titles, and renames the older design
    of the same place (" Retro" / " Classic") so the two never share a name. (What a visitor sees first, and in what
    order, is tools/curation.py: there the saying and season collections mix new and older picks with mix().)"""
    by = {c["slug"]: c for c in collections}
    for col, items in NEW.items():
        if col not in ON_SITE or col == "watercolor-cities":
            continue
        c = by[col]
        suf = {"places": "-poster", "world": "-poster"}.get(col, "-painted")
        for _, s, t in items:
            base = s[: -len(suf)]
            if base in c["order"]:
                old = c["titles"].get(base) or base.replace("-", " ").title()
                c["titles"][base] = old + OLD_SUFFIX[col]
        if col in MIXED:   # an older design with the same words, under another slug, is " Classic" too
            words = {t.lower() for _, _, t in items}
            for o in c["order"]:
                ot = c["titles"].get(o) or o.replace("-", " ").title()
                if ot.lower() in words:
                    c["titles"][o] = ot + OLD_SUFFIX[col]
        for _, s, t in items:
            c["titles"][s] = t
        new = [s for _, s, _ in items]
        old = [s for s in c["order"] if s not in set(new)]
        # collections the owners never curated show their first designs, then "See more": those mix too (8 Dec 2026)
        c["order"] = mix(new, old) if col in MIXED else new + old
