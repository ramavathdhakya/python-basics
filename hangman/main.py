import random
from logs import hangman_stages

words = [
    "electricity", "donkey", "hardware", "xerox", "transistor", "computer", "desktop",
    "engineering", "hangman", "circuit", "imagination", "robot", "memory", "power",
    "submarine", "chess", "resistance", "matrix", "function", "laser", "mechanism",
    "bodyguard", "titanic", "global", "ozone", "bridge", "technology", "spider",
    "pyramid", "sphere", "member", "warning", "yourself", "screen", "language",
    "system", "internet", "parameter", "traffic", "network", "filter", "nucleus",
    "automatic", "microphone", "cassette", "operation", "country", "beautiful",
    "picture", "teacher", "superman", "undertaker", "alarm", "process", "keyboard",
    "electron", "certificate", "grandfather", "landmark", "relativity", "eraser",
    "design", "football", "human", "musician", "egyptian", "elephant", "queen",
    "message", "wallpaper", "nationality", "answer", "wrong", "statement", "forest",
    "puzzle", "voltage", "current", "mathematics", "wisdom", "dream", "supermarket",
    "database", "collection", "barrier", "project", "sunlight", "figure", "graph",
    "battle", "hundred", "signal", "thousand", "transformation", "daughter",
    "communication", "microwave", "electronic", "peace", "wireless", "delete",
    "brain", "control", "prophet", "freedom", "harbour", "confidence", "positive",
    "harvest", "hunger", "woman", "children", "stranger", "garden", "pleasure",
    "between", "recognition", "tomorrow", "autumn", "monkey", "spring", "winter",
    "classification", "typewriter", "success", "difference", "acoustics", "astronomy",
    "agreement", "sorrow", "christmas", "silver", "birthday", "championship",
    "comfortable", "diffusion", "murder", "policeman", "science", "desert",
    "basketball", "blood", "funeral", "silence", "garment", "merchant", "spirit",
    "punishment", "measurement", "ocean", "digital", "illusion", "tyrant", "castle",
    "passion", "magician", "remedy", "knowledge", "threshold", "number", "vision",
    "expectation", "absence", "mystery", "morning", "device", "thoughts", "future",
    "mountain", "treasure", "machine", "whispering", "eternity", "reflection",
    "achievement", "lightning", "secret", "environment", "shepherd", "confusion",
    "grave", "promise", "honour", "reward", "temple", "distance", "eagle", "saturn",
    "finger", "belief", "crystal", "fashion", "direction", "captain", "moment",
    "permission", "logic", "analysis", "password", "english", "equalizer", "simulation",
    "emotion", "expression", "scissors", "trousers", "glasses", "dictionary",
    "chemistry", "induction", "detail", "widow", "wealth", "health", "disaster",
    "volcano", "poverty", "limitation", "perfect", "intelligence", "failure",
    "ignorance", "destination", "source", "resort", "satisfaction", "exam",
    "frequency", "selection", "substitution", "kingdom", "pattern", "management",
    "situation", "multiply", "treatment", "dollar", "intuition", "chapter", "magnet",
    "desire", "command", "action", "consciousness", "enemy", "security", "object",
    "happen", "happiness", "worry", "method", "tolerance", "error", "hesitation",
    "record", "tongue", "supply", "vibration", "stress", "despair", "restaurant",
    "television", "video", "audio", "layer", "mixture", "doorbell", "cousin", "beard",
    "finance", "production", "invisible", "excitement", "afternoon", "office",
    "illustration", "valley", "apartment", "necessary", "shortage", "almost",
    "furniture", "blanket", "suggestion", "overflow", "demonstration", "challenge",
    "compact", "tower", "question", "problem", "pressure", "beast", "encouragement",
    "afraid", "cavity", "appearance", "wonderful", "matter", "dimension", "business",
    "doubt", "conversation", "reaction", "psychology", "superstition", "smash",
    "horseshoe", "surprise", "nothing", "ladder", "opposite", "reality", "genius",
    "string", "destruction", "expensive", "painting", "chicken", "wishing",
    "profession", "hatred", "possession", "criticism", "zebra", "harmony",
    "personality", "overcome", "addition", "subtraction", "cipher", "encryption",
    "compression", "extension", "blessing", "meeting", "difficulty", "weapon",
    "against", "external", "internal", "legend", "servant", "secondary", "license",
    "directory", "statistics", "generation", "attraction", "sensitivity",
    "magnification", "someone", "symptom", "recipe", "service", "family", "island",
    "planet", "butterfly", "diving", "strength", "extreme", "opportunity",
    "illumination", "cable", "conflict", "interference", "receiver", "transmitter",
    "channel", "company", "grocery", "devil", "angel", "exactly", "document",
    "tutorial", "sound", "voice", "abbreviation", "abdomen", "abrupt", "absolute",
    "absorption", "abstract", "academy", "acceleration", "accident", "account",
    "acidification", "actress", "adaptation", "addiction", "adjustment", "admiration",
    "adoption", "advanced", "adventure", "advertisement", "agenda", "airport",
    "algorithm", "allocation", "aluminium", "ambiguity", "amphibian", "anaesthesia",
    "analogy", "anchor", "animation", "anode", "cathode", "apparent", "appendix",
    "approval", "approximation", "arbitrary", "architecture", "arithmetic",
    "arrangement", "article", "ascending", "ashamed", "asleep", "assassin",
    "assembly", "astonishment", "atmosphere", "awful", "bachelor", "backbone",
    "bacteria", "balance", "balloon", "banana", "barbecue", "baseball", "beaker",
    "beggar", "behaviour", "benefit", "bidirectional", "biology", "blackboard",
    "bladder", "bleeding", "blender", "bonus", "bottle", "bracket", "branch",
    "bubble", "bucket", "budget", "bullet", "burglar", "butcher", "bypass",
    "calculator", "calibration", "campaign", "cancellation", "candidate", "candle",
    "carpenter", "carriage", "cartoon", "cascade", "casual", "catalyst", "category",
    "cement", "ceremony", "chairman", "checkout", "chimney", "chocolate", "cigarette",
    "circumference", "civilization", "classroom", "clearance", "client", "coconut",
    "coincidence", "colleague", "competition", "kangaroo", "kidnap", "journal",
    "jockey", "iteration", "isometric", "isolation", "invitation", "institution",
    "injection", "humanity", "housekeeper", "history", "heaven", "greenhouse",
    "glory", "foundation", "formula", "fluctuation", "fiction", "emission",
    "elasticity", "earthquake", "dynamic", "doctorate", "divorce", "derivation",
    "virtue", "description"
]
daily_words = [
    "apple", "banana", "cat", "dog", "house", "car", "book", "pen", "school", "teacher",
    "student", "table", "chair", "water", "food", "milk", "bread", "egg", "coffee", "tea",
    "shirt", "pants", "shoes", "bag", "phone", "computer", "door", "window", "bed", "room",
    "family", "mother", "father", "brother", "sister", "child", "baby", "friend", "man", "woman",
    "boy", "girl", "day", "night", "morning", "evening", "sun", "moon", "star", "sky",
    "rain", "cloud", "tree", "flower", "leaf", "grass", "river", "sea", "mountain", "road",
    "bus", "train", "bike", "truck", "market", "shop", "money", "coin", "note", "bank",
    "food", "fruit", "vegetable", "rice", "meat", "fish", "salt", "sugar", "oil", "butter",
    "hand", "leg", "eye", "ear", "nose", "mouth", "head", "hair", "face", "finger",
    "music", "song", "dance", "game", "ball", "toy", "color", "red", "blue", "green"
]

random_word = random.choice(daily_words).upper()
stages = hangman_stages
lives = 7
print(random_word)
hanged = False
word_satus = ["_"] * len(random_word)
print(f"The word has {len(random_word)} letters {word_satus}. and you have {lives} lives.")
guessed_word = []
while not hanged and lives > 0:
    user = input("Enter your guess: ").upper()

    if user in guessed_word:
        print(f"You already guessed {user}")
        continue

    if user in random_word:
        guessed_word.append(user)
    else:
        print("Sorry wrong guess. Try again.")
        lives -= 1
        # reverse order: show stage based on lives left
        print(stages[lives])
        print(f"You have {lives} lives left")

    display = ""
    for letter in random_word:
        if letter in guessed_word:
            display += letter
        else:
            display += "_"

    print(display)

    if "_" not in display:
        hanged = True
        print("You won!")

if lives == 0:
    print(f"Game over! The word was {random_word}")
