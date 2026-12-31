"""The shop's collections, in display order. Each design is designs/<collection>/<slug>.svg."""

PRICE = 5          # every ready-made design
BUNDLE = (3, 12)   # any 3 designs for $12
VOLUME = [(100, 25), (50, 20), (20, 10)]   # magnets in the cart -> % off, designs and photos mixed
# A store-wide sale, applied by itself in the price (functions/pricing.js and assets/site.js SALE, same numbers).
# Two deals that never add up: % off the order, or free ready-made designs (buy N, get M free); the customer gets the
# better one. A "day" inside the sale can have a bigger % and free shipping. Times are UTC (05:00Z = midnight in Georgia).
SALE = {"name": "Black Friday", "start": "2026-11-20T05:00:00Z", "end": "2026-12-01T05:00:00Z", "pct": 20,
        "free": [[10, 6], [6, 3], [3, 1]],
        "days": [{"name": "Black Friday", "start": "2026-11-27T05:00:00Z", "end": "2026-11-28T05:00:00Z", "pct": 30, "freeShipping": True}]}

COLLECTIONS = [
    {
        "slug": "places", "name": "USA Places", "tag": "Travel posters across the United States",
        "blurb": "Painted travel posters of the cities, national parks and coastlines people love most across the United States of America.",
        "titles": {"washington-dc": "Washington, DC", "st-augustine": "St. Augustine", "st-louis": "St. Louis",
                  "blue-ridge": "Blue Ridge Parkway", "glacier": "Glacier National Park",
                  "statue-of-liberty": "Statue of Liberty"},
        "order": ["new-york", "statue-of-liberty", "san-francisco", "nashville", "yellowstone", "las-vegas", "chicago",
                 "grand-canyon", "washington-dc", "new-orleans", "miami-beach", "savannah", "atlanta", "honolulu",
                 "seattle", "boston", "charleston", "st-augustine", "philadelphia", "yosemite", "napa-valley",
                 "rocky-mountains", "big-sur", "florida-keys", "key-west", "outer-banks", "maine-coast",
                 "tybee-island", "cape-cod", "niagara-falls", "cape-canaveral", "austin", "san-antonio", "santa-fe",
                 "sedona", "arches", "monument-valley", "memphis", "lake-tahoe", "glacier", "grand-teton", "denali",
                 "great-smoky-mountains", "blue-ridge", "los-angeles", "san-diego", "portland", "maui", "st-louis",
                 "brooklyn", "annapolis", "badlands"],
    },
    {
        "slug": "ink-cities", "name": "Ink Cities", "tag": "Detailed pen-and-ink engravings",
        "blurb": "Richly drawn pen-and-ink scenes of the world's great cities, shaded like old engravings on warm paper.",
        "titles": {"rio": "Rio de Janeiro", "washington-dc": "Washington, DC"},
        "order": ["paris", "amsterdam", "barcelona", "kyoto", "edinburgh", "charleston", "venice", "rio", "savannah",
                 "chicago", "sydney", "istanbul", "new-york", "philadelphia", "havana", "prague", "austin",
                 "washington-dc", "rome", "miami", "new-orleans", "london", "los-angeles", "san-francisco", "denver",
                 "boston", "lisbon", "seattle", "nashville", "atlanta"],
    },
    {
        "slug": "city-sketches", "name": "City Sketches", "tag": "Clean line drawings of favorite cities",
        "blurb": "Crisp black line drawings of the cities we love, framed like pages from a travel sketchbook. Simple, graphic and easy to mix.",
        "titles": {"rio": "Rio de Janeiro", "washington-dc": "Washington, DC"},
        "order": ["london", "new-york", "lisbon", "kyoto", "prague", "chicago", "rome", "washington-dc", "new-orleans",
                 "san-francisco", "austin", "savannah", "istanbul", "nashville", "miami", "philadelphia",
                 "charleston", "boston", "sydney", "venice", "rio", "havana", "atlanta", "denver", "seattle",
                 "edinburgh", "amsterdam", "barcelona", "los-angeles", "paris"],
    },
    {
        "slug": "kitchen-words", "name": "Kitchen Words", "tag": "Little sayings for the fridge",
        "blurb": "Pen-and-ink drawings and hand lettering for the room where everyone ends up. Coffee, cake, tacos and a little chaos.",
        "titles": {"wine-oclock": "Wine O'Clock", "life-happens-coffee-helps": "Life Happens, Coffee Helps",
                  "pizza-love-language": "Pizza Is My Love Language", "but-first-coffee": "But First, Coffee",
                  "good-food-good-mood": "Good Food, Good Mood", "rise-and-shine": "Rise & Shine",
                  "kitchen-closed": "Kitchen Closed, This Chick Has Had It",
                  "heart-of-the-home": "The Kitchen Is the Heart of the Home",
                  "sorry-for-what-i-said-when-i-was-hungry": "Sorry for What I Said When I Was Hungry",
                  "eat-well-laugh-often-love-much": "Eat Well, Laugh Often, Love Much",
                  "youre-my-butter-half": "You're My Butter Half", "coffee-and-kindness": "Coffee & Kindness",
                  "eat-drink-and-be-cozy": "Eat, Drink & Be Cozy"},
        "order": ["kitchen-closed", "but-first-coffee", "rise-and-shine", "brunch-squad", "heart-of-the-home",
                 "bless-this-mess", "whisk-taker", "olive-you", "home-cooking", "kiss-the-cook", "dinner-is-served",
                 "sorry-for-what-i-said-when-i-was-hungry", "coffee-and-kindness", "good-food-good-mood",
                 "farmhouse-kitchen", "wine-oclock", "eat-well-laugh-often-love-much", "lettuce-eat",
                 "life-happens-coffee-helps", "made-with-love", "taco-tuesday", "best-thing-since-sliced-bread",
                 "youre-my-butter-half", "pizza-love-language", "donut-worry", "eat-cake", "eat-drink-and-be-cozy",
                 "gather", "home-sweet-home", "stay-cozy"],
    },
    {
        "slug": "night-sky", "name": "Night Sky", "tag": "Zodiac constellations",
        "blurb": "Every sign of the zodiac drawn as its real constellation, in gold and starlight on a deep night sky.",
        "titles": {"to-the-moon-and-back": "Love You to the Moon and Back", "sun-and-moon": "Sun & Moon",
                  "phases-of-the-moon": "Phases of the Moon", "over-the-moon": "Over the Moon",
                  "shoot-for-the-moon": "Shoot for the Moon", "make-a-wish": "Make a Wish"},
        "order": ["taurus", "to-the-moon-and-back", "leo", "scorpio", "make-a-wish", "gemini", "virgo", "sun-and-moon",
                 "sagittarius", "cancer", "capricorn", "over-the-moon", "aries", "pisces", "phases-of-the-moon",
                 "libra", "aquarius", "shoot-for-the-moon", "leo-symbol", "aries-symbol", "taurus-symbol",
                 "gemini-symbol", "cancer-symbol", "virgo-symbol", "libra-symbol", "scorpio-symbol",
                 "sagittarius-symbol", "capricorn-symbol", "aquarius-symbol", "pisces-symbol"],
    },
    {
        "slug": "birth-flowers", "name": "Birth Flowers", "tag": "A flower for every month",
        "blurb": "Delicate line drawings of the flower for each birth month. A sweet birthday gift that fits in a card.",
        "titles": {"may-lily-of-the-valley": "May · Lily of the Valley"},
        "order": ["january-carnation", "february-violet", "march-daffodil", "april-daisy", "may-lily-of-the-valley",
                  "june-rose", "july-larkspur", "august-poppy", "september-aster", "october-cosmos",
                  "november-chrysanthemum", "december-holly"],
    },
    {
        "slug": "bee-kind", "name": "Bee Kind", "tag": "Our honey-sweet signature",
        "blurb": "The house collection: happy bees, dripping honey and a few cheeky puns in our honey and black colors.",
        "titles": {"bees-knees": "The Bee's Knees", "mind-your-own-beeswax": "Mind Your Own Beeswax",
                  "sweet-as-honey": "Sweet as Honey", "honey-im-home": "Honey, I'm Home",
                  "bee-lieve-in-yourself": "Bee-lieve in Yourself", "you-are-bee-utiful": "You Are Bee-utiful",
                  "save-the-bees": "Save the Bees", "whats-the-buzz": "What's the Buzz?",
                  "hello-sunshine": "Hello, Sunshine", "bees-and-blossoms": "Bees & Blossoms",
                  "bee-in-my-bonnet": "Bee in My Bonnet", "oh-honey": "Oh, Honey", "life-is-sweet": "Life Is Sweet"},
        "order": ["bee-kind", "queen-bee", "you-are-my-honey", "bees-knees", "sweet-dreams", "hello-sunshine",
                 "bee-in-my-bonnet", "mind-your-own-beeswax", "wildflower-honey", "oh-honey", "let-it-bee",
                 "no-place-like-comb", "bee-happy", "sweet-as-honey", "life-is-sweet", "mama-bee", "bee-mine",
                 "bee-brave", "hive-sweet-hive", "honey-im-home", "busy-bee", "honeycomb", "whats-the-buzz",
                 "best-buds", "bee-lieve-in-yourself", "honey-pot", "bee-yourself", "you-are-bee-utiful",
                 "bees-and-blossoms", "save-the-bees"],
    },
    {
        "slug": "furry-friends", "name": "Furry Friends", "tag": "For dog and cat people",
        "blurb": "For the people whose fridge is really a photo wall of their pets.",
        "titles": {"adopt-dont-shop": "Adopt, Don't Shop", "who-rescued-who": "Who Rescued Who?",
                  "if-i-fits-i-sits": "If I Fits, I Sits", "the-cats-pajamas": "The Cat's Pajamas",
                  "best-friends-fur-ever": "Best Friends Fur-Ever", "paws-and-relax": "Paws & Relax",
                  "fur-real": "Are You Fur Real?", "home-is-where-the-dog-is": "Home Is Where the Dog Is",
                  "bark-less-wag-more": "Bark Less, Wag More", "small-but-mighty": "Small but Mighty",
                  "fluent-in-husky": "Fluent in Husky", "bird-watcher": "Professional Bird Watcher",
                  "dachshund": "Long Story Short"},
        "order": ["cat-mom", "crazy-cat-lady", "who-rescued-who", "if-i-fits-i-sits", "home-is-where-the-dog-is",
                 "treat-yo-self", "cat-dad", "fur-real", "the-cats-pajamas", "dog-mom", "good-boy", "bird-watcher",
                 "fluent-in-husky", "nap-queen", "paws-and-relax", "best-friends-fur-ever", "adopt-dont-shop",
                 "dog-dad", "orange-cat-energy", "good-luck-charm", "windows-down", "life-is-ruff", "dachshund",
                 "spoiled-rotten", "just-kitten-around", "small-but-mighty", "bark-less-wag-more", "wipe-your-paws",
                 "labrador", "tabby-cat"],
    },
    {
        "slug": "brasil", "name": "Brasil", "tag": "Saudade on the fridge",
        "blurb": "Our roots, in green and yellow. Little Brazilian words that don't fit in any other language.",
        "titles": {"cafe-com-leite": "Café com Leite", "cafune": "Cafuné", "bom-dia": "Bom Dia",
                  "calcadao-de-copacabana": "Calçadão de Copacabana", "casa-de-vo": "Casa de Vó",
                  "mae-e-mae": "Mãe é Mãe", "guarana": "Guaraná", "fitinha-do-bonfim": "Fitinha do Bonfim",
                  "pao-de-queijo": "Pão de Queijo", "gratidao": "Gratidão", "rede-na-varanda": "Rede na Varanda",
                  "feijoada-de-sabado": "Feijoada de Sábado", "cafe-passado": "Café Passado", "bah-tche": "Bah, Tchê!",
                  "uai-so": "Uai, Sô!", "oxe": "Oxe!", "acai-na-tigela": "Açaí na Tigela",
                  "domingo-e-dia-de-futebol": "Domingo é Dia de Futebol",
                  "churrasco-com-a-familia": "Churrasco com a Família", "ipe-amarelo": "Ipê Amarelo"},
        "order": ["calcadao-de-copacabana", "casa-de-vo", "mae-e-mae", "guarana", "festa-junina", "saudade",
                 "fitinha-do-bonfim", "coxinha", "pao-de-queijo", "tucano", "gratidao", "brasil", "rede-na-varanda",
                 "feijoada-de-sabado", "cafe-passado", "bah-tche", "uai-so", "oxe", "brigadeiro", "cafune",
                 "acai-na-tigela", "domingo-e-dia-de-futebol", "jabuticaba", "carnaval", "cafe-com-leite",
                 "tamo-junto", "churrasco-com-a-familia", "bom-dia", "ipe-amarelo", "vai-dar-certo"],
    },
    {
        # 12 Dec 2026 (Thiago): ChatGPT's 30 painted Brazilian dishes, shown inside the Brasil page (SECTIONS below)
        "slug": "sabores-do-brasil", "name": "Sabores do Brasil", "tag": "Brazil, one plate at a time",
        "blurb": "Hand-painted Brazilian favorites, from coxinha and pão de queijo to feijoada, moqueca and brigadeiro, "
                 "each with its name in Portuguese and a little note in English about what it is.",
        "titles": {}, "order": [],
    },
    # 12 Dec 2026 (Thiago): every Heritage country's dishes, each shown inside its country's page (SECTIONS below)
    {
        "slug": "american-flavors", "name": "American Flavors", "tag": "America, one plate at a time",
        "blurb": "Hand-painted American favorites, from apple pie and mac and cheese to clam chowder, gumbo and s'mores, each with a little note about what it is.",
        "titles": {}, "order": [],
    },
    {
        "slug": "sabores-de-mexico", "name": "Sabores de México", "tag": "México, one plate at a time",
        "blurb": "Hand-painted Mexican favorites, from mole poblano, pozole and tamales to churros and pan de muerto, each with its name in Spanish and a little note in English about what it is.",
        "titles": {}, "order": [],
    },
    {
        "slug": "blas-na-heireann", "name": "Blas na hÉireann", "tag": "Ireland, one plate at a time",
        "blurb": "Hand-painted Irish favorites, from Irish stew, colcannon and boxty to soda bread and barmbrack, each with a little note about what it is.",
        "titles": {}, "order": [],
    },
    {
        "slug": "sapori-d-italia", "name": "Sapori d'Italia", "tag": "Italy, one plate at a time",
        "blurb": "Hand-painted Italian favorites, from lasagne, carbonara and risotto alla milanese to panna cotta and sfogliatella, each with its name in Italian and a little note in English about what it is.",
        "titles": {}, "order": [],
    },
    {
        "slug": "sabores-de-puerto-rico", "name": "Sabores de Puerto Rico", "tag": "Puerto Rico, one plate at a time",
        "blurb": "Hand-painted Puerto Rican favorites, from lechón asado and pernil to alcapurrias, pastelón and flan de queso, each with its name in Spanish and a little note in English about what it is.",
        "titles": {}, "order": [],
    },
    {
        "slug": "lasang-pinoy", "name": "Lasang Pinoy", "tag": "The Philippines, one plate at a time",
        "blurb": "Hand-painted Filipino favorites, from kare-kare and sisig to bibingka, leche flan and pandesal, each with its Filipino name and a little note in English about what it is.",
        "titles": {}, "order": [],
    },
    {
        "slug": "desi-swaad", "name": "Desi Swaad", "tag": "India, one plate at a time",
        "blurb": "Hand-painted Indian favorites, from butter chicken and pani puri to dal makhani, gulab jamun and lassi, each with its Indian name and a little note in English about what it is.",
        "titles": {}, "order": [],
    },
    {
        "slug": "hanguk-ui-mat", "name": "Hanguk-ui Mat", "tag": "Korea, one plate at a time",
        "blurb": "Hand-painted Korean favorites, from bulgogi, japchae and galbi to mandu and patbingsu, each with its Korean name and a little note in English about what it is.",
        "titles": {}, "order": [],
    },
    {
        "slug": "nihon-no-aji", "name": "Nihon no Aji", "tag": "Japan, one plate at a time",
        "blurb": "Hand-painted Japanese favorites, from sushi, tempura and tonkatsu to dorayaki and melon pan, each with its Japanese name and a little note in English about what it is.",
        "titles": {}, "order": [],
    },
    {
        "slug": "gefseis-tis-elladas", "name": "Gefseis tis Elladas", "tag": "Greece, one plate at a time",
        "blurb": "Hand-painted Greek favorites, from moussaka, gyros and dolmades to galaktoboureko and baklavas, each with its Greek name and a little note in English about what it is.",
        "titles": {}, "order": [],
    },
    {
        "slug": "saveurs-de-france", "name": "Saveurs de France", "tag": "France, one plate at a time",
        "blurb": "Hand-painted French favorites, from croissant and boeuf bourguignon to crème brûlée and tarte tatin, each with its name in French and a little note in English about what it is.",
        "titles": {}, "order": [],
    },
    {
        "slug": "holidays", "name": "Holidays & Dates", "tag": "A magnet for every date",
        "blurb": "Little gifts for every date on the calendar: New Year, Valentine's, Easter, Mother's and Father's Day, graduation, the 4th, Thanksgiving and birthdays.",
        "titles": {"happy-4th": "Happy 4th", "xoxo": "XOXO", "lucky": "Lucky", "congrats-grad": "Congrats, Grad!",
                  "happy-galentines": "Happy Galentine's", "pot-of-gold": "Pot of Gold",
                  "earth-day-every-day": "Earth Day, Every Day", "thank-you-teacher": "Thank You, Teacher",
                  "mom-youre-the-best": "Mom, You're the Best", "worth-the-hassle": "The Tassel Was Worth the Hassle",
                  "red-white-and-blue": "Red, White & Blue", "so-long-summer": "So Long, Summer",
                  "back-to-school": "Back to School"},
        "order": ["cheers", "happy-new-year", "xoxo", "be-my-valentine", "sweet-on-you", "happy-galentines", "lucky",
                 "pot-of-gold", "hoppy-easter", "happy-easter", "earth-day-every-day", "thank-you-teacher",
                 "best-mom-ever", "mom-youre-the-best", "congrats-grad", "worth-the-hassle", "best-dad-ever",
                 "reel-cool-dad", "just-married", "happy-4th", "red-white-and-blue", "so-long-summer",
                 "back-to-school", "thankful", "grateful", "happy-hanukkah", "happy-holidays", "happy-birthday",
                 "happy-anniversary", "welcome-baby", "new-home"],
    },
    {
        "slug": "world", "name": "World Places", "tag": "Travel posters from around the globe",
        "blurb": "Our colorful travel posters go abroad: Paris at sunset, Mount Fuji in cherry blossom season, the blue domes of Santorini and more.",
        "titles": {"chichen-itza": "Chichén Itzá", "rio-de-janeiro": "Rio de Janeiro", "cancun": "Cancún",
                  "quebec-city": "Québec City"},
        "order": ["paris", "santorini", "japan", "kyoto", "rio-de-janeiro", "iceland", "florence", "petra", "budapest",
                 "london", "machu-picchu", "venice", "amsterdam", "quebec-city", "edinburgh", "ha-long-bay", "rome",
                 "marrakech", "swiss-alps", "bora-bora", "sydney", "cartagena", "cinque-terre", "hong-kong", "berlin",
                 "chichen-itza", "lisbon", "istanbul", "patagonia", "prague", "bangkok", "amalfi-coast", "havana",
                 "provence", "seoul", "cairo", "milford-sound", "dublin", "taj-mahal", "athens", "buenos-aires",
                 "norway", "cape-town", "porto", "banff", "barcelona", "great-wall", "mykonos", "pisa", "tokyo",
                 "dubrovnik", "cancun", "vienna", "bali", "dubai"],
    },
    {
        "slug": "fall", "name": "Fall", "tag": "Pumpkins, leaves and cozy sweaters",
        "blurb": "Warm rust, mustard and olive for the coziest season of the year.",
        "titles": {"oh-my-gourd": "Oh My Gourd!", "pumpkin-spice": "Pumpkin Spice & Everything Nice",
                  "autumn-is-calling": "Autumn Is Calling", "rainy-days-good-books": "Rainy Days & Good Books",
                  "whooo-loves-fall": "Whooo Loves Fall?",
                  "autumn-leaves-pumpkins-please": "Autumn Leaves & Pumpkins Please",
                  "save-room-for-pie": "Save Room for Pie", "scenic-route": "Take the Scenic Route",
                  "happy-fall-yall": "Happy Fall, Y'all", "stick-with-me": "Stick With Me",
                  "boots-and-blankets": "Boots & Blankets"},
        "order": ["cozy-season", "pumpkin-patch", "whooo-loves-fall", "cat-nap-season", "gather-together", "harvest",
                 "hello-fall", "save-room-for-pie", "harvest-moon", "autumn-leaves-pumpkins-please", "cider-mill",
                 "scarf-season", "forage", "stick-with-me", "farmers-market", "oh-my-gourd", "happy-fall-yall",
                 "apple-picking", "scenic-route", "autumn-is-calling", "leaf-me-alone", "falling-for-you",
                 "give-thanks", "pumpkin-spice", "pick-your-own", "misty-mornings", "sunflower-fields",
                 "sweater-weather", "rainy-days-good-books", "boots-and-blankets"],
    },
    {
        "slug": "halloween", "name": "Halloween", "tag": "Spooky season",
        "blurb": "Ghosts, bats, black cats and a few bad puns. Spooky, never scary.",
        "titles": {"boo": "Boo!", "here-for-the-boos": "Here for the Boos", "witches-brew": "Witches' Brew",
                  "whooos-there": "Whooo's There?", "ghouls-night-out": "Ghouls' Night Out",
                  "broom-with-a-view": "Broom with a View", "eye-of-newt": "Eye of Newt",
                  "trick-or-treat": "Trick or Treat", "sweet-and-spooky": "Sweet & Spooky",
                  "just-chillin": "Just Chillin'", "witch-way": "Witch Way?", "enter-if-you-dare": "Enter If You Dare"},
        "order": ["purrfectly-spooky", "official-candy-inspector", "whooos-there", "witch-way", "enter-if-you-dare",
                 "just-chillin", "witches-brew", "carve-out-some-fun", "here-for-the-boos", "nevermore",
                 "happy-haunting", "broom-with-a-view", "haunted-hotel", "spooky-season", "sweet-and-spooky",
                 "trick-or-treat", "too-cute-to-spook", "glow-getter", "happy-halloween", "boo", "wrap-it-up",
                 "witch-please", "eye-of-newt", "hang-in-there", "home-sweet-haunt", "stay-spooky", "the-witch-is-in",
                 "creep-it-real", "full-moon-club", "ghouls-night-out"],
    },
    {
        "slug": "christmas", "name": "Christmas", "tag": "Merry little gifts",
        "blurb": "Stocking stuffers and gift toppers for the merriest time of the year, including a little Feliz Natal.",
        "titles": {"merry-and-bright": "Merry & Bright", "ho-ho-ho": "Ho Ho Ho!", "tis-the-season": "'Tis the Season",
                  "seasons-greetings": "Season's Greetings", "peace-on-earth": "Peace on Earth",
                  "hung-with-care": "Hung with Care", "wrapped-with-love": "Wrapped with Love",
                  "cookies-for-santa": "Cookies for Santa", "trim-the-tree": "Trim the Tree",
                  "hes-been-here": "He's Been Here", "warm-and-cozy": "Warm & Cozy", "noel": "Noël",
                  "north-pole-post-office": "North Pole Post Office"},
        "order": ["home-for-christmas", "merry-christmas", "let-it-snow", "seasons-greetings", "peace-on-earth",
                 "silent-night", "feliz-natal", "chill-out", "hung-with-care", "sleigh-all-day", "warmest-wishes",
                 "winter-wonder", "believe", "hes-been-here", "cookies-for-santa", "warm-and-cozy",
                 "hot-cocoa-season", "gingerbread-lane", "noel", "tis-the-season", "trim-the-tree",
                 "north-pole-post-office", "merry-and-bright", "joy-to-the-world", "snow-much-fun", "ho-ho-ho",
                 "oh-deer", "naughty-or-nice", "fresh-cut-trees", "wrapped-with-love"],
    },
    {
        "slug": "summer", "name": "Summer", "tag": "Sun, sea and good vibes",
        "blurb": "Bright, beachy colors for long days, salty hair and endless sunsets.",
        "titles": {"lifes-a-beach": "Life's a Beach", "salty-air-sandy-hair": "Salty Air, Sandy Hair",
                  "pinch-me-im-on-vacation": "Pinch Me, I'm on Vacation", "surfs-up": "Surf's Up",
                  "sip-sip-hooray": "Sip Sip Hooray!", "shell-yeah": "Shell Yeah!",
                  "sandy-toes-sun-kissed-nose": "Sandy Toes, Sun-Kissed Nose", "beach-please": "Beach, Please",
                  "dog-days-of-summer": "Dog Days of Summer"},
        "order": ["aloha", "one-in-a-melon", "endless-summer", "float-on", "pinch-me-im-on-vacation", "surfs-up",
                 "golden-hour", "fresh-lemonade", "sea-you-soon", "beach-days", "stay-cool", "summer-nights",
                 "happy-camper", "whale-hello-there", "lake-life", "coastal-living", "beach-please", "vitamin-sea",
                 "sip-sip-hooray", "dog-days-of-summer", "go-with-the-flow", "ice-cream-social", "stay-sunny",
                 "good-vibes-only", "lifes-a-beach", "shell-yeah", "sunshine-state-of-mind", "chill-out",
                 "salty-air-sandy-hair", "sandy-toes-sun-kissed-nose"],
    },
    {
        "slug": "bumper-stickers", "name": "Bumper Stickers", "tag": "Retro sayings, fridge edition",
        "blurb": "Retro bumper sticker sayings that are way too good for a car. Funny, sweet and a little sassy.",
        "titles": {"honk-if-youre-happy": "Honk If You're Happy", "moms-taxi": "Mom's Taxi",
                  "powered-by-coffee": "Powered by Coffee & Chaos", "i-brake-for-coffee": "I Brake for Coffee",
                  "my-other-car-is-a-broom": "My Other Car Is a Broom",
                  "work-hard-nap-harder": "Work Hard, Nap Harder", "normal-is-boring": "Normal Is Boring",
                  "be-the-good": "Be the Good", "do-more-of-what-makes-you-happy": "Do More of What Makes You Happy",
                  "my-other-car-is-a-minivan": "My Other Car Is a Minivan",
                  "id-rather-be-at-the-beach": "I'd Rather Be at the Beach",
                  "caution-kids-singing": "Caution: Kids Singing", "dog-on-board": "Dog on Board",
                  "powered-by-snacks": "Powered by Snacks",
                  "this-car-stops-at-all-yard-sales": "This Car Stops at All Yard Sales",
                  "are-we-there-yet": "Are We There Yet?", "zero-point-zero": "0.0 (And Proud of It)",
                  "next-exit-adventure": "Next Exit: Adventure",
                  "if-you-can-read-this": "If You Can Read This, Close the Fridge!",
                  "running-on-dad-jokes": "Running on Dad Jokes", "free-hugs-full-service": "Free Hugs, Full Service",
                  "dont-follow-me-im-lost-too": "Don't Follow Me, I'm Lost Too"},
        "order": ["i-brake-for-coffee", "are-we-there-yet", "if-you-can-read-this", "moms-taxi",
                 "grandma-parking-only", "honk-if-youre-happy", "next-exit-adventure", "dont-follow-me-im-lost-too",
                 "zero-point-zero", "powered-by-coffee", "running-on-dad-jokes", "gone-fishing", "adventure-awaits",
                 "certified-backseat-driver", "free-hugs-full-service", "dog-on-board", "good-things-take-time",
                 "honk-if-you-love-tacos", "caution-kids-singing", "work-hard-nap-harder", "my-other-car-is-a-broom",
                 "sunday-driver", "powered-by-snacks", "normal-is-boring", "be-the-good",
                 "do-more-of-what-makes-you-happy", "id-rather-be-at-the-beach", "this-car-stops-at-all-yard-sales",
                 "my-other-car-is-a-minivan", "road-trip-ready"],
    },
    {
        "slug": "home-notes", "name": "Home Notes", "tag": "Soft colors, kind words",
        "blurb": "Gentle words in soft colors for moms, grandmas and anyone who needs a little sunshine.",
        "titles": {"grandmas-kitchen": "Grandma's Kitchen", "theres-no-place-like-home": "There's No Place Like Home",
                  "youve-got-this": "You've Got This", "grandpas-workshop": "Grandpa's Workshop",
                  "friends-welcome-family-always": "Friends Welcome, Family Always",
                  "the-best-things-in-life-are-the-people-we-love": "The Best Things in Life Are the People We Love",
                  "all-because-two-people-fell-in-love": "All Because Two People Fell in Love",
                  "home-is-where-the-heart-is": "Home Is Where the Heart Is",
                  "life-is-better-on-the-porch": "Life Is Better on the Porch",
                  "one-day-at-a-time": "One Day at a Time", "the-laundry-can-wait": "The Laundry Can Wait",
                  "thank-you-for-being-you": "Thank You for Being You", "dad-jokes-loading": "Dad Jokes Loading..."},
        "order": ["theres-no-place-like-home", "our-happy-place", "welcome-home", "you-are-my-sunshine",
                 "love-lives-here", "make-yourself-at-home", "home-is-where-the-heart-is",
                 "all-because-two-people-fell-in-love", "family-is-everything", "grandmas-kitchen",
                 "the-best-things-in-life-are-the-people-we-love", "mom-knows-best", "you-are-loved",
                 "friends-welcome-family-always", "grandpas-workshop", "one-day-at-a-time", "breathe", "be-still",
                 "thank-you-for-being-you", "kindness-is-free", "our-little-nest", "life-is-better-on-the-porch",
                 "the-laundry-can-wait", "dad-jokes-loading", "love-you-more", "family", "hello-sunshine", "blessed",
                 "choose-joy", "youve-got-this"],
    },
    {
        "slug": "mexico", "name": "México", "tag": "Con cariño, from home",
        "blurb": "Hand-painted love letters to México: pan dulce and café de olla, papel picado and talavera, monarchs and marigolds, and the little phrases that sound like home.",
        "titles": {"viva-mexico": "¡Viva México!", "dia-de-muertos": "Día de Muertos", "tacos-al-pastor": "Tacos al Pastor", "que-padre": "¡Qué Padre!", "calavera-de-azucar": "Calavera de Azúcar", "cafe-de-olla": "Café de Olla", "salsa-de-molcajete": "Salsa de Molcajete", "echale-ganas": "¡Échale Ganas!", "dale-dale-dale": "¡Dale, Dale, Dale!", "con-carino": "Con Cariño", "noche-de-tamales": "Noche de Tamales", "elote-con-todo": "Elote con Todo", "colibri": "Colibrí", "la-cocina-de-mi-abuela": "La Cocina de Mi Abuela", "tortillas-hechas-a-mano": "Tortillas Hechas a Mano", "mi-casa-es-su-casa": "Mi Casa Es Su Casa", "la-familia-es-primero": "La Familia Es Primero", "el-aguacate": "El Aguacate", "el-mercado": "El Mercado", "la-chancla": "La Chancla", "mi-familia": "Mi Familia", "pan-dulce": "Pan Dulce", "mariposa-monarca": "Mariposa Monarca"},
        "order": ["viva-mexico", "dia-de-muertos", "talavera", "tacos-al-pastor", "que-padre", "la-chancla", "calavera-de-azucar", "mi-casa-es-su-casa", "pan-dulce", "cafe-de-olla", "salsa-de-molcajete", "jacarandas", "mariposa-monarca", "el-aguacate", "el-mercado", "echale-ganas", "mi-familia", "dale-dale-dale", "guanajuato", "con-carino", "ahorita", "la-familia-es-primero", "noche-de-tamales", "jalisco", "elote-con-todo", "xochimilco", "colibri", "la-cocina-de-mi-abuela", "serenata", "tortillas-hechas-a-mano"],
    },
    {
        "slug": "italia", "name": "Italia", "tag": "Mangia, the fridge is set",
        "blurb": "Hand-painted love letters to Italy, from Nonna's Sunday sauce and the moka on the stove to lemons over the Amalfi sea and gondolas at dusk.",
        "titles": {"il-sugo-della-domenica": "Il Sugo della Domenica", "la-cucina-della-nonna": "La Cucina della Nonna", "pasta-fatta-in-casa": "Pasta Fatta in Casa", "a-tavola": "A Tavola!", "che-bello": "Che Bello!", "mangia": "Mangia!", "cin-cin": "Cin Cin!", "un-caffe": "Un Caffè", "tiramisu": "Tiramisù", "la-moka": "La Moka", "ti-voglio-bene": "Ti Voglio Bene", "la-dolce-vita": "La Dolce Vita", "piano-piano": "Piano Piano", "erbe-aromatiche": "Erbe Aromatiche", "buon-natale": "Buon Natale", "pizza-margherita": "Pizza Margherita", "al-mercato": "Al Mercato", "la-vendemmia": "La Vendemmia"},
        "order": ["limoncello", "la-moka", "venezia", "ti-voglio-bene", "burano", "il-sugo-della-domenica", "cannoli", "che-bello", "la-dolce-vita", "caprese", "roma", "pizza-margherita", "toscana", "mangia", "piano-piano", "tiramisu", "erbe-aromatiche", "gelato", "buon-natale", "a-tavola", "cin-cin", "la-cucina-della-nonna", "sicilia", "basilico", "pasta-fatta-in-casa", "famiglia", "napoli", "un-caffe", "al-mercato", "la-vendemmia"],
    },
    {
        "slug": "japan", "name": "Japan", "tag": "Itadakimasu, fridge",
        "blurb": "Hand-painted everyday Japan, from onigiri and steaming ramen to lantern-lit Kyoto alleys, snow monkeys in the onsen and a beckoning lucky cat.",
        "titles": {"fuji-san": "Fuji-san", "maneki-neko": "Maneki-neko", "wabi-sabi": "Wabi-sabi", "wan-wan": "Wan Wan!", "ganbatte": "Ganbatte!", "irasshaimase": "Irasshaimase!"},
        "order": ["kyoto", "miyajima", "konbanwa", "ramen", "maneki-neko", "onsen", "wan-wan", "kazoku", "fuji-san", "tsuru", "itadakimasu", "osechi", "koi", "ganbatte", "sento", "mejiro", "kotatsu", "tadaima", "sakura", "onigiri", "matcha", "daruma", "wabi-sabi", "irasshaimase", "kawaii", "furin", "arigatou", "nami", "mochi", "omiyage"],
    },
    {
        "slug": "great-masters", "name": "Great Masters", "tag": "A tiny museum on your fridge",
        "blurb": "The world's most beloved paintings, from Van Gogh's starry skies to Hokusai's Great Wave and Klimt's gold, hand-painted in each master's own brushwork.",
        "titles": {"cafe-terrace-at-night": "Café Terrace at Night", "impression-sunrise": "Impression, Sunrise", "sunday-on-la-grande-jatte": "A Sunday on La Grande Jatte", "wanderer-above-the-sea-of-fog": "Wanderer above the Sea of Fog", "still-life-with-apples": "Still Life with Apples", "hunters-in-the-snow": "Hunters in the Snow", "tiger-in-a-tropical-storm": "Tiger in a Tropical Storm", "walk-on-the-beach": "Walk on the Beach", "view-of-delft": "View of Delft", "wheatfield-with-cypresses": "Wheat Field with Cypresses", "plum-garden": "Plum Garden in Kameido", "tree-of-life": "The Tree of Life", "spring-mucha": "Spring (Mucha)", "the-fighting-temeraire": "The Fighting Temeraire"},
        "order": ["the-starry-night", "cafe-terrace-at-night", "the-great-wave", "almond-blossoms", "the-kiss", "plum-garden", "red-fuji", "water-lilies", "sunflowers", "wheatfield-with-cypresses", "irises", "the-scream", "tree-of-life", "impression-sunrise", "sunday-on-la-grande-jatte", "the-japanese-footbridge", "the-bedroom", "the-little-street", "view-of-delft", "birch-forest", "several-circles", "the-fighting-temeraire", "wanderer-above-the-sea-of-fog", "hunters-in-the-snow", "still-life-with-apples", "poppy-field", "sudden-shower", "tiger-in-a-tropical-storm", "walk-on-the-beach", "spring-mucha"],
    },
    {
        "slug": "storybook-classics", "name": "Storybook Classics", "tag": "For the bookworms",
        "blurb": "Hand-painted book-plate magnets for bookworms: beloved classics from Alice and Peter Pan to Dracula and Gatsby, each with its own painted scene and a favorite line.",
        "titles": {"alice-in-wonderland": "Alice's Adventures in Wonderland", "the-wonderful-wizard-of-oz": "The Wonderful Wizard of Oz", "pride-and-prejudice": "Pride and Prejudice", "anne-of-green-gables": "Anne of Green Gables", "moby-dick": "Moby-Dick", "romeo-and-juliet": "Romeo and Juliet", "the-wind-in-the-willows": "The Wind in the Willows", "winnie-the-pooh": "Winnie-the-Pooh", "around-the-world-in-eighty-days": "Around the World in Eighty Days", "twenty-thousand-leagues-under-the-sea": "Twenty Thousand Leagues Under the Sea", "through-the-looking-glass": "Through the Looking-Glass", "hope-is-the-thing-with-feathers": "\"Hope\" Is the Thing with Feathers"},
        "order": ["the-raven", "peter-pan", "the-secret-garden", "sherlock-holmes", "the-velveteen-rabbit", "dracula", "hamlet", "alice-in-wonderland", "don-quixote", "the-great-gatsby", "the-wind-in-the-willows", "the-odyssey", "jane-eyre", "romeo-and-juliet", "the-wonderful-wizard-of-oz", "around-the-world-in-eighty-days", "treasure-island", "little-women", "twenty-thousand-leagues-under-the-sea", "frankenstein", "moby-dick", "walden", "anne-of-green-gables", "through-the-looking-glass", "pride-and-prejudice", "winnie-the-pooh", "the-jungle-book", "robinson-crusoe", "hope-is-the-thing-with-feathers", "heidi"],
    },
    {
        "slug": "korea", "name": "Korea", "tag": "Jeong on the fridge",
        "blurb": "Hand-painted love letters to Korea: halmeoni's kitchen, bubbling tteokbokki, Jeju's sea women and the warm feeling of jeong.",
        "titles": {"eommas-gimbap": "Eomma's Gimbap", "hwaiting": "Hwaiting!", "kimchi-jjigae": "Kimchi Jjigae", "kkachi-horangi": "Kkachi Horangi", "dol-hareubang": "Dol Hareubang", "jal-meokgesseumnida": "Jal Meokgesseumnida", "uri-jip": "Uri Jip", "yut-nori": "Yut Nori"},
        "order": ["saranghae", "bibimbap", "halmeoni", "eommas-gimbap", "jeong", "tteokbokki", "kkachi-horangi", "hanbok", "gyeongbokgung", "chuseok", "haenyeo", "kimchi-jjigae", "hwaiting", "hotteok", "jangdokdae", "mugunghwa", "tteokguk", "uri-jip", "namsan", "bungeoppang", "pojangmacha", "samgyeopsal", "ramyeon", "kimchi", "gyul", "dol-hareubang", "boseong", "jal-meokgesseumnida", "jjimjilbang", "yut-nori"],
    },
    {
        "slug": "ireland", "name": "Ireland", "tag": "A hundred thousand welcomes",
        "blurb": "Ireland in gouache: the kettle on, brown bread and a sup of tea, céad míle fáilte, the Claddagh and the wild Atlantic coast.",
        "titles": {"brown-bread-and-tea": "Brown Bread & Tea", "cead-mile-failte": "Céad Míle Fáilte", "ceol-agus-craic": "Ceol agus Craic", "claddagh": "The Claddagh", "eire": "Éire", "giants-causeway": "Giant's Causeway", "go-raibh-maith-agat": "Go Raibh Maith Agat", "grand-drying-day": "A Grand Drying Day", "grannys-kitchen": "Granny's Kitchen", "irish-harp": "Cláirseach", "itll-be-grand": "It'll Be Grand", "its-baltic": "It's Baltic!", "la-fheile-padraig": "Lá Fhéile Pádraig", "may-the-road-rise": "May the Road Rise to Meet You", "nollaig-shona": "Nollaig Shona", "puffin": "Puifín", "seamrog": "Seamróg", "slainte": "Sláinte", "spideog": "Spideog", "the-bog-road": "The Bog Road", "the-full-irish": "The Full Irish", "the-kettles-on": "The Kettle's On", "cliffs-of-moher": "Cliffs of Moher", "irish-traffic-jam": "Irish Traffic Jam", "aran-islands": "Aran Islands"},
        "order": ["cead-mile-failte", "slainte", "may-the-road-rise", "the-kettles-on", "claddagh", "mammy", "itll-be-grand", "cliffs-of-moher", "brown-bread-and-tea", "grannys-kitchen", "irish-traffic-jam", "its-baltic", "eire", "galway", "la-fheile-padraig", "spideog", "seamrog", "the-full-irish", "ceol-agus-craic", "irish-harp", "go-raibh-maith-agat", "nollaig-shona", "samhain", "connemara", "giants-causeway", "glendalough", "puffin", "aran-islands", "grand-drying-day", "the-bog-road"],
    },
    {
        "slug": "americana", "name": "Americana", "tag": "Grew up American, painted",
        "blurb": "Everyday America in gouache: chrome diners and pie on the windowsill, county fairs, Friday-night lights, the drive-in and the porch where y'all come back now.",
        "titles": {"pie-and-coffee": "Pie & Coffee", "american-as-apple-pie": "American as Apple Pie", "the-mother-road": "The Mother Road", "small-town-big-heart": "Small Town, Big Heart", "home-for-the-holidays": "Home for the Holidays", "low-and-slow": "Low & Slow", "hot-dog": "Hot Dog!", "drive-in-tonight": "Drive-In Tonight", "smores": "S'mores", "yall-come-back-now": "Y'all Come Back Now", "howdy-partner": "Howdy, Partner", "take-me-out-to-the-ball-game": "Take Me Out to the Ball Game", "letters-from-home": "Letters from Home", "land-of-the-free": "Land of the Free", "down-on-the-farm": "Down on the Farm", "pass-the-gravy": "Pass the Gravy", "home-sweet-home": "Home Sweet Home"},
        "order": ["county-fair", "small-town-big-heart", "drive-in-tonight", "land-of-the-free", "down-on-the-farm", "root-beer-float", "pie-and-coffee", "american-as-apple-pie", "home-sweet-home", "school-days", "take-me-out-to-the-ball-game", "the-mother-road", "fourth-of-july", "deep-dish", "short-stack", "home-for-the-holidays", "yall-come-back-now", "smores", "lemonade-stand", "heartland", "bald-eagle", "friday-night-football", "pass-the-gravy", "wicked-good", "sweet-tea", "hot-dog", "letters-from-home", "bless-your-heart", "low-and-slow", "howdy-partner"],
    },
    {
        "slug": "fairy-tales", "name": "Fairy Tales & Myths", "tag": "Once upon a fridge",
        "blurb": "The old stories, freshly painted: Grimm and Andersen fairy tales, Aesop's fables, the Arabian Nights and the great myths of Greece and the North.",
        "titles": {"ali-baba": "Open, Sesame!", "hansel-and-gretel": "Hansel & Gretel", "jack-and-the-beanstalk": "Jack and the Beanstalk", "little-red-riding-hood": "Little Red Riding Hood", "mjolnir": "Mjölnir", "pandoras-box": "Pandora's Box", "puss-in-boots": "Puss in Boots", "sinbad-the-sailor": "Sinbad the Sailor", "the-elves-and-the-shoemaker": "The Elves & the Shoemaker", "the-fox-and-the-grapes": "The Fox and the Grapes", "the-frog-prince": "The Frog Prince", "the-little-mermaid": "The Little Mermaid", "the-princess-and-the-pea": "The Princess & the Pea", "the-snow-queen": "The Snow Queen", "the-tortoise-and-the-hare": "The Tortoise & the Hare", "the-trojan-horse": "The Trojan Horse", "the-ugly-duckling": "The Ugly Duckling", "king-arthur": "King Arthur", "robin-hood": "Robin Hood", "sleeping-beauty": "Sleeping Beauty", "snow-white": "Snow White"},
        "order": ["little-red-riding-hood", "rapunzel", "hansel-and-gretel", "the-little-mermaid", "cinderella", "the-princess-and-the-pea", "sleeping-beauty", "jack-and-the-beanstalk", "snow-white", "the-snow-queen", "aladdin", "persephone", "icarus", "pegasus", "pandoras-box", "the-ugly-duckling", "thumbelina", "the-tortoise-and-the-hare", "the-fox-and-the-grapes", "goldilocks", "the-frog-prince", "puss-in-boots", "the-elves-and-the-shoemaker", "king-arthur", "robin-hood", "ali-baba", "sinbad-the-sailor", "the-trojan-horse", "yggdrasil", "mjolnir"],
    },
    {
        "slug": "wise-words", "name": "Wise Words", "tag": "Great thinkers, small magnets",
        "blurb": "Timeless lines from the world's great thinkers, from Lao Tzu and Socrates to Seneca and Shakespeare, each painted as a little scene.",
        "titles": {"a-single-step": "A Journey of a Thousand Miles", "a-thing-of-beauty": "A Thing of Beauty", "ars-longa": "Ars Longa, Vita Brevis", "cogito-ergo-sum": "Cogito, Ergo Sum", "cultivate-our-garden": "Il Faut Cultiver Notre Jardin", "eureka": "Eureka!", "heaven-under-our-feet": "Heaven Is Under Our Feet", "hitch-your-wagon-to-a-star": "Hitch Your Wagon to a Star", "i-cannot-live-without-books": "I Cannot Live Without Books", "learning-without-thought": "Learning Without Thought", "life-speeds-by": "While We Are Postponing, Life Speeds By", "master-of-himself": "Master of Himself", "one-swallow": "One Swallow Does Not Make a Summer", "per-aspera-ad-astra": "Per Aspera ad Astra", "philosophy-begins-in-wonder": "Philosophy Begins in Wonder", "que-sais-je": "Que Sais-Je?", "shoulders-of-giants": "The Shoulders of Giants", "such-stuff-as-dreams": "Such Stuff as Dreams", "the-heart-has-its-reasons": "The Heart Has Its Reasons", "the-love-which-moves-the-sun": "The Love Which Moves the Sun", "the-same-river-twice": "The Same River Twice", "the-soul-is-dyed": "The Soul Is Dyed by Its Thoughts", "the-unexamined-life": "The Unexamined Life", "to-thine-own-self-be-true": "To Thine Own Self Be True", "well-done": "Well Done Is Better Than Well Said", "know-thyself": "Know Thyself", "carpe-diem": "Carpe Diem", "festina-lente": "Festina Lente", "gutta-cavat-lapidem": "Gutta Cavat Lapidem", "omnia-vincit-amor": "Omnia Vincit Amor"},
        "order": ["carpe-diem", "a-single-step", "per-aspera-ad-astra", "such-stuff-as-dreams", "to-thine-own-self-be-true", "know-thyself", "the-unexamined-life", "omnia-vincit-amor", "philosophy-begins-in-wonder", "the-heart-has-its-reasons", "i-cannot-live-without-books", "hitch-your-wagon-to-a-star", "shoulders-of-giants", "cogito-ergo-sum", "eureka", "festina-lente", "life-speeds-by", "master-of-himself", "the-same-river-twice", "cultivate-our-garden", "a-thing-of-beauty", "heaven-under-our-feet", "the-soul-is-dyed", "ars-longa", "learning-without-thought", "que-sais-je", "the-love-which-moves-the-sun", "gutta-cavat-lapidem", "one-swallow", "well-done"],
    },
    {
        "slug": "philippines", "name": "Pilipinas", "tag": "Kain na, on the fridge",
        "blurb": "Hand-painted love letters to the Philippines, from adobo in the palayok and the parol in the window to Lola's tumba-tumba, the tsinelas at the door and the balikbayan box on its way home.",
        "titles": {"kain-na": "Kain Na!", "halo-halo": "Halo-Halo", "ingat": "Ingat!", "hay-naku": "Hay Naku!", "gigil": "Gigil!", "isa-pang-kanta": "Isa Pang Kanta!", "taho": "Tahooo!", "sari-sari-store": "Sari-Sari Store", "mabuhay": "Mabuhay!"},
        "order": ["kain-na", "adobo", "halo-halo", "lola", "balikbayan-box", "maligayang-pasko", "ingat", "sinigang", "lumpia", "pancit", "lechon", "mahal-kita", "salamat-po", "kilig", "hay-naku", "bahala-na", "nanay", "tatay", "tuloy-po-kayo", "magandang-umaga", "taho", "ube", "simbang-gabi", "sari-sari-store", "isa-pang-kanta", "gigil", "banaue", "el-nido", "tarsier", "mabuhay"],
    },
    {
        "slug": "india", "name": "India", "tag": "Chai, masala and home",
        "blurb": "From cutting chai and Nani's kitchen to Diwali diyas and three pressure-cooker whistles, little painted pieces of ghar for every desi fridge.",
        "titles": {"chai": "Chai?", "chalo": "Chalo!", "kai-po-che": "Kai Po Che!", "ekdum-filmy": "Ekdum Filmy!", "holi-hai": "Holi Hai!", "howzat": "Howzat!", "its-not-ice-cream": "It's Not Ice Cream", "bas-one-more-roti": "Bas, One More Roti", "nanis-kitchen": "Nani's Kitchen"},
        "order": ["shubh-deepavali", "masala-dabba", "its-not-ice-cream", "chai", "maa-ke-haath-ka-khana", "ekdum-filmy", "taj-mahal", "kerala", "teen-seeti", "chalo", "mor", "thoda-adjust-karo", "dadi-ke-laddoo", "jalebi", "filter-kaapi", "dosa", "nazar-na-lage", "holi-hai", "kai-po-che", "bas-one-more-roti", "jugaad", "samosa", "biryani", "rakhi", "mango-season", "baarish", "namaste", "howzat", "jaipur", "nanis-kitchen"],
    },
    {
        "slug": "puerto-rico", "name": "Puerto Rico", "tag": "Boricua on the fridge",
        "blurb": "Hand-painted love letters to la Isla del Encanto, from the coquí's song and mofongo in the pilón to Abuela's rocking chair and kites over El Morro, for boricuas everywhere.",
        "titles": {"coqui": "Coquí", "bendicion": "Bendición, Abuela", "wepa": "¡Wepa!", "flamboyan": "Flamboyán", "arroz-con-gandules": "Arroz con Gandules", "ay-bendito": "¡Ay, Bendito!", "cafe-colao": "Café Colao", "pa-lante": "Pa’lante", "capicu": "¡Capicú!", "bahia-bioluminiscente": "Bahía Bioluminiscente", "dia-de-reyes": "Día de Reyes", "llegamos": "¡Llegamos!", "a-comer": "¡Nene, a Comer!", "pinones": "Piñones"},
        "order": ["coqui", "viejo-san-juan", "bendicion", "wepa", "el-morro", "boricua", "flamboyan", "arroz-con-gandules", "pasteles", "coquito", "ay-bendito", "mofongo", "vejigante", "cafe-colao", "mi-isla", "pa-lante", "parranda", "capicu", "el-yunque", "bahia-bioluminiscente", "dia-de-reyes", "llegamos", "mami", "piraguas", "tostones", "a-comer", "pinones", "chinas", "quesitos", "tembleque"],
    },
    {
        "slug": "greece", "name": "Greece", "tag": "Yia mas from the fridge",
        "blurb": "From yiayia's tapsi of spanakopita and the evil-eye mati by the door to blue domes, red Easter eggs and a frappé on the beach. Kali orexi, and siga siga!",
        "titles": {"yia-mas": "Yia Mas!", "ftou-ftou": "Ftou, Ftou!", "kalimera": "Kalimera!", "opa": "Opa!", "kali-orexi": "Kali Orexi!", "chronia-polla": "Chronia Polla!", "frappe": "Frappé", "apo-to-chorio": "Apo to Chorio"},
        "order": ["ftou-ftou", "yiayia", "santorini", "philotimo", "spanakopita", "philoxenia", "yia-mas", "kafedaki", "agapi-mou", "kalo-pascha", "siga-siga", "athina", "pappou", "kefi", "loukoumades", "horiatiki", "kalimera", "apo-to-chorio", "opa", "kala-christougenna", "mykonos", "ellada-mou", "spiti-mou", "chronia-polla", "frappe", "kalokairi", "meteora", "avgolemono", "kali-orexi", "souvlaki"],
    },
    {
        "slug": "france", "name": "France", "tag": "Joie de vivre on the fridge",
        "blurb": "Everyday French life in hand-painted gouache: the morning baguette, a café crème au comptoir, Mamie's cocotte and l'heure de l'apéro, for every family that signs off with bisous.",
        "titles": {"cafe-creme": "Café Crème", "cocorico": "Cocorico!", "mont-saint-michel": "Mont-Saint-Michel", "bon-appetit": "Bon Appétit!", "le-marche": "Le Marché", "crepes": "Crêpes", "la-mariniere": "La Marinière", "galette-des-rois": "Galette des Rois", "le-gouter": "Le Goûter", "l-heure-de-l-apero": "L'Heure de l'Apéro", "oh-la-la": "Oh Là Là!", "bonjour": "Bonjour!", "c-est-la-vie": "C'est la Vie", "joie-de-vivre": "Joie de Vivre", "on-tire-ou-on-pointe": "On Tire ou On Pointe?", "petit-a-petit": "Petit à Petit", "val-de-loire": "Val de Loire", "le-14-juillet": "Le 14 Juillet", "porte-bonheur": "Porte-Bonheur", "bonne-fete": "Bonne Fête"},
        "order": ["la-baguette", "cafe-creme", "bisous", "mamie", "l-heure-de-l-apero", "oh-la-la", "bonjour", "le-fromage", "cocorico", "c-est-la-vie", "mont-saint-michel", "petit-a-petit", "la-mariniere", "galette-des-rois", "le-marche", "mon-petit-chou", "ma-petite-maison", "macarons", "on-tire-ou-on-pointe", "le-14-juillet", "la-madeleine", "porte-bonheur", "bonne-fete", "val-de-loire", "crepes", "le-gouter", "les-bouquinistes", "bon-appetit", "joie-de-vivre", "papi"],
    },
    {
        "slug": "mythology", "name": "Mythology", "tag": "The great myths, hand-painted",
        "blurb": "The world's great myths, from Medusa's shield and Odin's ravens to the Boat of Ra and Maui's fishhook, painted like the plates of an old illustrated book of legends.",
        "titles": {"athenas-owl": "Athena's Owl", "baba-yagas-hut": "Baba Yaga's Hut", "bifrost": "Bifröst", "huginn-and-muninn": "Huginn & Muninn", "mauis-fishhook": "Maui's Fishhook", "romulus-and-remus": "Romulus & Remus", "the-boat-of-ra": "The Boat of Ra", "the-churning-of-the-ocean": "The Churning of the Ocean", "the-dragons-pearl": "The Dragon's Pearl", "the-weighing-of-the-heart": "The Weighing of the Heart", "thors-goats": "Thor's Goats"},
        "order": ["medusa", "quetzalcoatl", "the-simurgh", "mauis-fishhook", "orpheus", "the-labyrinth", "gilgamesh", "fenrir", "the-phoenix", "baba-yagas-hut", "the-boat-of-ra", "kitsune", "the-golden-fleece", "poseidon", "the-selkie", "bifrost", "athenas-owl", "huginn-and-muninn", "the-dragons-pearl", "prometheus", "sleipnir", "the-sirens", "amaterasu", "bastet", "the-sphinx", "the-weighing-of-the-heart", "the-moon-rabbit", "romulus-and-remus", "thors-goats", "the-churning-of-the-ocean"],
    },
    {
        "slug": "horror", "name": "Horror Classics", "tag": "Tales of terror, beautifully told",
        "blurb": "The great tales of terror and old folklore monsters, painted like vintage pulp covers, silent-film cards and penny dreadfuls: moonlight, fog and candle glow, all dread and no gore.",
        "titles": {"jekyll-and-hyde": "Dr Jekyll & Mr Hyde", "the-monkeys-paw": "The Monkey's Paw", "the-pit-and-the-pendulum": "The Pit and the Pendulum", "the-fall-of-the-house-of-usher": "The Fall of the House of Usher", "the-masque-of-the-red-death": "The Masque of the Red Death", "the-hound-of-the-baskervilles": "The Hound of the Baskervilles", "the-picture-of-dorian-gray": "The Picture of Dorian Gray", "the-call-of-cthulhu": "The Call of Cthulhu", "the-phantom-of-the-opera": "The Phantom of the Opera", "the-turn-of-the-screw": "The Turn of the Screw", "the-house-on-the-hill": "The House on the Hill", "double-double-toil-and-trouble": "Double, Double, Toil and Trouble", "will-o-the-wisp": "Will-o'-the-Wisp", "the-signal-man": "The Signal-Man", "spring-heeled-jack": "Spring-Heeled Jack"},
        "order": ["dracula", "nosferatu", "the-headless-horseman", "the-masque-of-the-red-death", "bloody-mary", "the-call-of-cthulhu", "the-fall-of-the-house-of-usher", "krampus", "the-jersey-devil", "the-tell-tale-heart", "jekyll-and-hyde", "the-banshee", "double-double-toil-and-trouble", "the-phantom-of-the-opera", "the-picture-of-dorian-gray", "the-house-on-the-hill", "the-monkeys-paw", "the-cursed-tomb", "will-o-the-wisp", "la-llorona", "the-pit-and-the-pendulum", "the-hound-of-the-baskervilles", "frankenstein", "the-graveyard-bell", "the-invisible-man", "the-demeter", "the-werewolf", "the-signal-man", "the-turn-of-the-screw", "spring-heeled-jack"],
    },
]

# Dec 2026: the painted designs (tools/painted.py) go first in their collections; Watercolor Cities is new
import painted as _painted  # noqa: E402
COLLECTIONS.append(_painted.WATERCOLOR)
_painted.apply(COLLECTIONS)

DISPLAY = [  # most popular first; seasonal ones also move up/down by date on the site (SEASONAL below)
    "places", "world", "watercolor-cities", "ink-cities", "city-sketches",
    "fall", "halloween", "horror",
    "furry-friends", "kitchen-words",
    "americana", "american-flavors", "mexico", "sabores-de-mexico", "ireland", "blas-na-heireann", "italia", "sapori-d-italia",
    "puerto-rico", "sabores-de-puerto-rico", "philippines", "lasang-pinoy", "india", "desi-swaad", "korea", "hanguk-ui-mat",
    "japan", "nihon-no-aji", "brasil", "sabores-do-brasil", "greece", "gefseis-tis-elladas", "france", "saveurs-de-france",
    "great-masters", "mythology", "home-notes", "bee-kind", "night-sky", "birth-flowers",
    "storybook-classics", "fairy-tales", "wise-words", "holidays", "bumper-stickers",
    "christmas", "summer"]
COLLECTIONS.sort(key=lambda c: DISPLAY.index(c["slug"]))

# Faith (Nov 2026): one collection per faith, each design in English, Portuguese and Spanish (tools/faith_catalog.py).
import copy as _cp  # noqa: E402
from faith_catalog import FAITH_COLLECTIONS, FAITH_GROUP  # noqa: E402
COLLECTIONS.extend(_cp.deepcopy(FAITH_COLLECTIONS))

# When a seasonal collection is in season (MMDD, inclusive) the site moves it up, right after the place collections;
# out of season it moves to the end.
SEASONAL = {"fall": (820, 1130), "halloween": (901, 1031), "horror": (901, 1031), "christmas": (1101, 1225), "summer": (501, 831)}

# Parent collections: one page that gathers several collections (shown as sub-collections).
GROUPS = [
    {"slug": "heritage", "name": "Heritage", "tag": "A little piece of home",
     "blurb": "Hand-painted magnets from the cultures we carry with us: the foods, words, places and little rituals of home, "
              "for everyone who misses a country, grew up between two, or simply fell in love with one.",
     "children": ["americana", "mexico", "ireland", "italia", "puerto-rico", "philippines", "india", "korea", "japan", "brasil", "greece", "france"]},
]

# The home page spotlight changes with the calendar. (start MM-DD, end MM-DD), first match wins.
SEASONS = [
    ("12-26", "01-03", "Cheers to a new year", "New Year", "Start the year with a little sparkle: magnets, cards, bookmarks and stickers.", "holidays",
     [("holidays", "happy-new-year"), ("holidays", "cheers"), ("christmas", "merry-and-bright-classic"), ("night-sky", "to-the-moon-and-back")], ("#1D2B44", "#F6EFE0", "#E2B857")),
    ("01-04", "02-14", "Little love notes", "Valentine's Day", "Sweet little things for the people you love: magnets, cards, bookmarks and stickers.", "holidays",
     [("holidays", "be-my-valentine"), ("holidays", "xoxo"), ("holidays", "happy-galentines"), ("bee-kind", "bee-mine-classic")], ("#F4C7C3", "#3A2E2A", "#C2343A")),
    ("02-15", "03-17", "Dreaming of somewhere warm", "Late winter", "Beat the last cold weeks with a little sunshine.", "world",
     [("world", "santorini-poster"), ("places", "honolulu-poster"), ("world", "bora-bora-poster"), ("places", "san-diego-poster")], ("#2E7D4F", "#F6EFE0", "#F3D27A")),
    ("03-18", "04-20", "Hello, spring", "Easter & spring", "Bunnies, daisies and daffodils for the first warm days.", "holidays",
     [("holidays", "happy-easter"), ("bee-kind", "bee-happy-classic"), ("great-masters", "almond-blossoms"), ("great-masters", "irises")], ("#E8E1F5", "#2B2118", "#7A5BB5")),
    ("04-21", "05-11", "For the best mom ever", "Mother's Day", "Small, thoughtful gifts for moms, grandmas and everyone who mothers us.", "holidays",
     [("holidays", "best-mom-ever"), ("furry-friends", "dog-mom-classic"), ("holidays", "thank-you-teacher"), ("great-masters", "water-lilies")], ("#F8D7DD", "#3A2E2A", "#C2343A")),
    ("05-12", "05-31", "Big days, little thank-yous", "Graduations & weddings", "For the teachers, the newlyweds and every big day worth a toast.", "holidays",
     [("holidays", "thank-you-teacher"), ("holidays", "just-married"), ("holidays", "cheers"), ("bee-kind", "bee-brave-classic")], ("#F6EFE0", "#1F2F4D", "#C2343A")),
    ("06-01", "06-21", "For the best dad ever", "Father's Day", "Coffee, naps and dad jokes: the essentials.", "holidays",
     [("holidays", "reel-cool-dad"), ("bumper-stickers", "running-on-dad-jokes"), ("kitchen-words", "but-first-coffee-classic"), ("bumper-stickers", "gone-fishing")], ("#1F2F4D", "#F6EFE0", "#E9B949")),
    ("06-22", "07-04", "Land of the free", "4th of July", "Stars, stripes and the American places we love.", "holidays",
     [("americana", "land-of-the-free"), ("places", "statue-of-liberty-poster"), ("places", "washington-dc-poster"), ("americana", "small-town-big-heart")], ("#F6EFE0", "#1F2F4D", "#B23A3A")),
    ("07-05", "08-31", "Endless summer", "Summer", "Bright, beachy things for long days and salty hair.", "summer",
     [("summer", "salty-air-sandy-hair-classic"), ("summer", "lifes-a-beach-classic"), ("summer", "vitamin-sea-classic"), ("summer", "beach-please")], ("#FF6F59", "#FFFFFF", "#FFC93C")),
    ("09-01", "10-14", "Hello, fall", "Fall", "Pumpkins, falling leaves and sweater weather. Our coziest collection is here.", "fall",
     [("fall", "pumpkin-spice-classic"), ("fall", "falling-for-you-classic"), ("fall", "hello-fall"), ("fall", "pumpkin-patch")], ("#4A2F1E", "#F6EDE0", "#D9A23B")),
    ("10-15", "10-31", "Spooky season is here", "Halloween", "Ghosts, bats and black cats. Spooky, never scary.", "halloween",
     [("halloween", "witch-please-classic"), ("halloween", "stay-spooky-classic"), ("halloween", "happy-halloween"), ("halloween", "whooos-there")], ("#151515", "#F6EFE0", "#E8833A")),
    ("11-01", "11-27", "Gather & give thanks", "Thanksgiving", "Cozy little gifts for the table, the hosts and the people we are thankful for.", "fall",
     [("fall", "give-thanks"), ("fall", "pumpkin-patch"), ("fall", "happy-fall-yall"), ("kitchen-words", "eat-well-laugh-often-love-much")], ("#B4532A", "#F6EDE0", "#F3D27A")),
    ("11-28", "12-25", "Merry little gifts", "Christmas", "Stocking stuffers and gift toppers for the merriest time of the year.", "christmas",
     [("christmas", "merry-and-bright-classic"), ("christmas", "naughty-or-nice-classic"), ("christmas", "home-for-christmas"), ("christmas", "merry-christmas")], ("#1E4D3A", "#F6EFE0", "#E9B949")),
]

# What each season shows next to its magnets on the home page: cards, a bookmark and stickers (Thiago, 30 Dec 2026)
SEASON_PAPER = {
    "12-26": [("card", "new-year-toast"), ("bookmark", "one-more-chapter"), ("sticker-pack", ['_paper/sticker/cute-space-04', '_paper/sticker/cute-space-05', '_paper/sticker/cute-love-10', '_paper/sticker/cute-cafe-11']), ("card", "new-year-midnight")],
    "01-04": [("card", "valentine-roses"), ("bookmark", "dream-a-little"), ("sticker-pack", ['_paper/sticker/cute-love-06', '_paper/sticker/cute-love-01', '_paper/sticker/cute-love-08', '_paper/sticker/cute-love-11']), ("card", "love-kittens")],
    "02-15": [("card", "st-patrick-clovers"), ("bookmark", "honolulu"), ("sticker-pack", ['_paper/sticker/cute-sea-03', '_paper/sticker/cute-sea-12', '_paper/sticker/cute-plant-01', '_paper/sticker/cute-plant-02']), ("card", "thinking-sunshine")],
    "03-18": [("card", "easter-nest"), ("bookmark", "bloom"), ("sticker-pack", ['_paper/sticker/cute-farm-08', '_paper/sticker/cute-farm-11', '_paper/sticker/cute-love-08', '_paper/sticker/cute-frog-05']), ("card", "easter-meadow")],
    "04-21": [("card", "mom-peonies"), ("bookmark", "for-you-mom"), ("sticker-pack", ['_paper/sticker/cute-love-08', '_paper/sticker/cute-plant-05', '_paper/sticker/cute-farm-03', '_paper/sticker/cute-love-10']), ("card", "mom-little-nest")],
    "05-12": [("card", "graduation-books"), ("bookmark", "thank-you-teacher"), ("sticker-pack", ['_paper/sticker/cute-book-03', '_paper/sticker/cute-book-02', '_paper/sticker/cute-love-07', '_paper/sticker/cute-love-01']), ("card", "wedding-swans")],
    "06-01": [("card", "dad-kraft"), ("bookmark", "yosemite"), ("sticker-pack", ['_paper/sticker/cute-dino-01', '_paper/sticker/cute-cafe-12', '_paper/sticker/cute-farm-10', '_paper/sticker/cute-dog-01']), ("card", "dad-morning-coffee")],
    "06-22": [("card", "fourth-of-july-stars"), ("bookmark", "statue-of-liberty"), ("sticker-pack", ['_paper/sticker/cute-dog-01', '_paper/sticker/cute-farm-12', '_paper/sticker/cute-farm-10', '_paper/sticker/cute-space-03']), ("card", "july4-meadow")],
    "07-05": [("card", "birthday-friend"), ("bookmark", "florida-keys"), ("sticker-pack", ['_paper/sticker/cute-sea-01', '_paper/sticker/cute-sea-07', '_paper/sticker/cute-sea-10', '_paper/sticker/cute-cafe-05']), ("card", "thinking-lagoon")],
    "09-01": [("card", "thinking-terracotta"), ("bookmark", "into-the-woods"), ("sticker-pack", ['_paper/sticker/cute-forest-01', '_paper/sticker/cute-forest-08', '_paper/sticker/cute-forest-07', '_paper/sticker/cute-book-08']), ("card", "teacher-pear")],
    "10-15": [("card", "halloween-porch"), ("bookmark", "stay-up-late"), ("sticker-pack", ['_paper/sticker/cute-magic-03', '_paper/sticker/cute-magic-12', '_paper/sticker/cute-book-10', '_paper/sticker/cute-forest-09']), ("card", "halloween-midnight")],
    "11-01": [("card", "thanksgiving-pears"), ("bookmark", "blue-ridge-parkway"), ("sticker-pack", ['_paper/sticker/cute-forest-03', '_paper/sticker/cute-forest-08', '_paper/sticker/cute-cafe-02', '_paper/sticker/cute-farm-03']), ("card", "thank-you-wheat")],
    "11-28": [("card", "christmas-wreath"), ("bookmark", "winter-reading"), ("sticker-pack", ['_paper/sticker/cute-cafe-11', '_paper/sticker/cute-faith-06', '_paper/sticker/cute-forest-05', '_paper/sticker/cute-faith-05']), ("card", "christmas-window")],
}

# Gift guide cards on the home page: (title, line, link inside the site)
GIFTS = [
    ("For coffee lovers", "Coffee first, everything else later.", "shop.html?q=coffee"),
    ("For travelers", "Their favorite places, near and far.", "collections/world.html"),
    ("Birthday gifts", "Their star sign, in gold and starlight.", "collections/night-sky.html"),
    ("For pet people", "Dog moms, cat ladies and rescuers.", "collections/furry-friends.html"),
    ("For the kitchen", "Bless this mess, but first, coffee.", "collections/kitchen-words.html"),
    ("Brazilian at heart", "Saudade, cafuné and pão de queijo.", "collections/brasil.html"),
]

FEATURED = [("world", "japan"), ("ink-cities", "atlanta"), ("bee-kind", "bee-kind"), ("bumper-stickers", "i-brake-for-coffee"),
            ("night-sky", "leo"), ("kitchen-words", "bless-this-mess"), ("places", "savannah"), ("brasil", "saudade")]


def title_for(col, slug):
    if slug in col["titles"]:
        return col["titles"][slug]
    if col["slug"] == "birth-flowers":
        month, flower = slug.split("-", 1)
        return f"{month.title()} · {flower.replace('-', ' ').title()}"
    return slug.replace("-", " ").title()


# ---- curation: the site shows only the owners' selection (tools/curation.py); everything else stays archived ----
import copy as _copy  # noqa: E402

from curation import BEFORE, CLASSICS, HERITAGE, SHOWN, VITRINE  # noqa: E402

ALL_COLLECTIONS = _copy.deepcopy(COLLECTIONS)   # the full archive (also first-version "classic" designs), for old orders
for (_c, _s), (_oc, _os, _t) in CLASSICS.items():
    _col = next(c for c in ALL_COLLECTIONS if c["slug"] == _c)
    _col["titles"][_s] = _t
    if _s not in _col["order"]:
        _col["order"].append(_s)

# the Faith collections are shown whole (every design, all three languages; the site filters by language), right after Holidays
_SHOWN = {}
for _k, _v in SHOWN.items():
    _SHOWN[_k] = _v
    if _k == "holidays":
        for _fc in FAITH_COLLECTIONS:
            _SHOWN[_fc["slug"]] = list(_fc["order"])
SHOWN = _SHOWN


def _col_arch_order(slug):
    """A collection's older designs (not the painted ones), in archive order."""
    return [s for s in next(c for c in ALL_COLLECTIONS if c["slug"] == slug)["order"] if not s.endswith("-painted")]


COLLECTIONS = []
for _slug, _order in SHOWN.items():
    _col = _copy.deepcopy(next(c for c in ALL_COLLECTIONS if c["slug"] == _slug))
    _missing = [s for s in _order if s not in _col["order"]]
    assert not _missing, f"curation: {_slug} has no {_missing}"
    _col["order"] = list(_order)
    # 8 Dec 2026 (Thiago): the saying and season collections mix new and older designs. Where the owners had no
    # earlier picks, the older ones are the first ones the collection used to show (MORE_FIRST, below)
    if _slug in _painted.MIXED and not BEFORE.get(_slug):
        _older = [s for s in _col_arch_order(_slug) if s not in _order][:9]
        _col["order"] = _painted.mix(list(_order), _older)
    COLLECTIONS.append(_col)
DISPLAY = list(SHOWN)
HERITAGE_ALL = list(GROUPS[0]["children"])   # every heritage country in the archive
GROUPS[0]["all"] = HERITAGE_ALL
GROUPS.append(_copy.deepcopy(FAITH_GROUP))
GROUPS[0]["children"] = list(HERITAGE)
FEATURED = list(VITRINE)
SEASONAL = dict(SEASONAL)   # Horror Classics goes with Halloween, picked or not


# ---- "See more" (owners, 3 Nov 2026): every archived design is back, behind a "See more" button. The owners' selection
# above still comes first and is all a visitor sees at first; collections that weren't selected show their first
# MORE_FIRST designs, then the rest behind the button, and the collections themselves sit behind "See more collections".
MORE_FIRST = 9
for _col in COLLECTIONS:
    _arch = next(c for c in ALL_COLLECTIONS if c["slug"] == _col["slug"])
    _col["more"] = [s for s in _arch["order"] if s not in _col["order"]]
    _first = [s for s in BEFORE.get(_col["slug"], []) if s in _col["more"]]   # the owners' earlier picks lead "See more"
    _col["more"] = _first + [s for s in _col["more"] if s not in _first]

# Since "See more", the newer version of most classics is on the site too (behind the button), so both pages, cart lines
# and order lines had the same name ("Cat Mom" twice). Per the rule in curation.py, a classic says "Classic" whenever its
# newer version is also shown (15 Nov 2026).
for _col in COLLECTIONS:
    _arch = next(c for c in ALL_COLLECTIONS if c["slug"] == _col["slug"])
    _on_site = set(_col["order"]) | set(_col["more"])
    for (_c, _s), (_oc, _os, _t) in CLASSICS.items():
        _base = _s[: -len("-classic")]
        if _c == _col["slug"] and _s in _on_site and _base in _on_site and not _col["titles"][_s].endswith("Classic"):
            _col["titles"][_s] = _arch["titles"][_s] = _col["titles"][_s] + " Classic"
MORE_COLLECTIONS = []
for _arch in ALL_COLLECTIONS:
    if _arch["slug"] in SHOWN:
        continue
    _col = _copy.deepcopy(_arch)
    _col["order"], _col["more"] = _col["order"][:MORE_FIRST], _col["order"][MORE_FIRST:]
    MORE_COLLECTIONS.append(_col)

# 3 Nov 2026, later: every collection is visible like the others (no "See more collections"), and Heritage has all its
# countries again, Brasil included. Inside a collection the owners' picks still come first, the rest behind "See more".
COLLECTIONS.extend(MORE_COLLECTIONS)
MORE_COLLECTIONS = []
GROUPS[0]["children"] = list(HERITAGE_ALL)

# Nov 2026: the designs with words, in every site language (tools/design_langs.py)
import design_langs as _dl  # noqa: E402
_dl.apply(COLLECTIONS, ALL_COLLECTIONS)

# 8 Dec 2026: designs taken off the shop (Amazon took Winnie-the-Pooh down as a Disney trademark; Thiago: off
# everywhere). They stay in ALL_COLLECTIONS, so old orders still find them; the stores skip them too
# (functions/etsy-listings.json "retired").
RETIRED = {"storybook-classics": {"winnie-the-pooh"}}
for _col in COLLECTIONS:
    _gone = RETIRED.get(_col["slug"])
    if not _gone:
        continue
    _keep = lambda s: not any(s == g or s.startswith(g + "-") for g in _gone)  # noqa: E731 (its language versions too)
    _col["order"] = [s for s in _col["order"] if _keep(s)]
    _col["more"] = [s for s in _col.get("more", []) if _keep(s)]
    if _col.get("alt"):
        _col["alt"] = {k: v for k, v in _col["alt"].items() if _keep(k)}
FEATURED = [f for f in FEATURED if f[1] not in RETIRED.get(f[0], set())]

# 9 Dec 2026 (Thiago): the older colored place magnets ("Retro" and "Classic" in USA Places and World Places) come off
# everywhere; only the new painted posters stay there (Watercolor, Ink and Sketch cities stay as they are). They stay in
# ALL_COLLECTIONS, so old orders still find them. The stores: functions/store-off.js.
OLD_PLACES = ("places", "world")
for _col in COLLECTIONS:
    if _col["slug"] not in OLD_PLACES:
        continue
    _new = lambda s: "-poster" in s  # noqa: E731 (the painted ones and their language versions)
    _col["order"] = [s for s in _col["order"] if _new(s)]
    _col["more"] = [s for s in _col.get("more", []) if _new(s)]
    if _col.get("alt"):
        _col["alt"] = {k: v for k, v in _col["alt"].items() if _new(k)}
FEATURED = [f for f in FEATURED if f[0] not in OLD_PLACES or "-poster" in f[1]]


# 12 Dec 2026 (Thiago): each Heritage country's dishes ("Sabores do Brasil", "Sapori d'Italia"...) live INSIDE that
# country's collection, as a section at the end of its page, not as a collection of their own. They keep their own slug,
# so their product pages, cart lines and feed ids stay the same; their old collection page sends visitors to the section.
SECTIONS = {"brasil": ["sabores-do-brasil"], "mexico": ["sabores-de-mexico"], "italia": ["sapori-d-italia"],
            "puerto-rico": ["sabores-de-puerto-rico"], "philippines": ["lasang-pinoy"], "india": ["desi-swaad"],
            "korea": ["hanguk-ui-mat"], "japan": ["nihon-no-aji"], "france": ["saveurs-de-france"],
            "greece": ["gefseis-tis-elladas"], "ireland": ["blas-na-heireann"], "americana": ["american-flavors"]}
SECTION_OF = {kid: parent for parent, kids in SECTIONS.items() for kid in kids}
