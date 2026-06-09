from django.shortcuts import render, get_object_or_404

# ── Static data (no database needed) ──────────────────────────────────────────
PLAYERS = [
    {
        "id": 1,
        "name": "joao pedro",
        "club": "Chelsea",
        "league": "Premier League",
        "nationality": "BRazilian",
        "position": "Forward",
        "age": 24,
        "jersey": 9,
        "foot": "Left",

        "goals": 36,
        "assists": 8,
        "appearances": 35,
        "minutes": 2890,
        "pass_accuracy": 72,
        "rating": 9.4,
        "bio": (
            "The Brazilian beast. Joao Pedro has redefined what a modern striker "
            "looks like — a relentless goal-scorer with elite physical attributes "
            "and a finishing instinct that is virtually unmatched in world football."
        ),
        "attributes": [
            {"name": "Finishing", "value": 97},
            {"name": "Positioning", "value": 95},
            {"name": "Heading", "value": 91},
            {"name": "Pace", "value": 89},
            {"name": "Strength", "value": 88},
            {"name": "Dribbling", "value": 72},
        ],
    },
    {
        "id": 2,
        "name": "Vinicius Jr.",
        "club": "Real Madrid",
        "league": "La Liga",
        "nationality": "🇧🇷 Brazilian",
        "position": "Forward",
        "age": 24,
        "jersey": 7,
        "foot": "Right",
        
        "goals": 24,
        "assists": 14,
        "appearances": 34,
        "minutes": 2760,
        "pass_accuracy": 80,
        "rating": 9.2,
        "bio": (
            "Electric. Unpredictable. Unstoppable. Vinicius Jr. is the most "
            "dangerous attacker in world football when he's at his best, "
            "combining blistering pace with mesmerising footwork and a "
            "Champions League pedigree that speaks for itself."
        ),
        "attributes": [
            {"name": "Pace", "value": 97},
            {"name": "Dribbling", "value": 95},
            {"name": "Finishing", "value": 84},
            {"name": "Agility", "value": 94},
            {"name": "Vision", "value": 80},
            {"name": "Strength", "value": 68},
        ],
    },
    {
        "id": 3,
        "name": "Rodri",
        "club": "Man City",
        "league": "Premier League",
        "nationality": "🇪🇸 Spanish",
        "position": "Midfielder",
        "age": 28,
        "jersey": 16,
        "foot": "Right",
    
        "goals": 8,
        "assists": 11,
        "appearances": 32,
        "minutes": 2640,
        "pass_accuracy": 94,
        "rating": 9.1,
        "bio": (
            "The Ballon d'Or winner. Rodri is the heartbeat of two of the "
            "world's best teams — Manchester City and Spain. His game "
            "intelligence, positional mastery, and passing range make him "
            "the best defensive midfielder of his generation."
        ),
        "attributes": [
            {"name": "Passing", "value": 96},
            {"name": "Positioning", "value": 95},
            {"name": "Interceptions", "value": 91},
            {"name": "Vision", "value": 90},
            {"name": "Composure", "value": 93},
            {"name": "Pace", "value": 72},
        ],
    },
    {
        "id": 4,
        "name": "Estevao Willian",
        "club": "Chelsea",
        "league": "EPL",
        "nationality": "🇪🇸 Spanish",
        "position": "Forward",
        "age": 17,
        "jersey": 10,
        "foot": "Right",
        
        "goals": 18,
        "assists": 20,
        "appearances": 36,
        "minutes": 2800,
        "pass_accuracy": 83,
        "rating": 9.0,
        "bio": (
            "Born on the day Lionel Messi won his first Copa América, "
            "Lamine Yamal already looks destined for the very top. "
            "His composure, creativity, and delivery at just 17 years old "
            "is nothing short of extraordinary."
        ),
        "attributes": [
            {"name": "Dribbling", "value": 92},
            {"name": "Creativity", "value": 94},
            {"name": "Pace", "value": 88},
            {"name": "Crossing", "value": 89},
            {"name": "Finishing", "value": 80},
            {"name": "Strength", "value": 61},
        ],
    },
    {
        "id": 5,
        "name": "Palmer",
        "club": "Chelsea",
        "league": "EPL",
        "nationality": "English",
        "position": "Midfielder",
        "age": 26,
        "jersey": 12,
        "foot": "Right",
        
        "goals": 7,
        "assists": 16,
        "appearances": 33,
        "minutes": 2700,
        "pass_accuracy": 91,
        "rating": 8.7,
        "bio": (
            "The most creative right back in the history of football — now "
            "reinvented as a midfielder at Real Madrid. TAA's vision, "
            "delivery, and range of passing are on a completely different "
            "level to any other defender on the planet."
        ),
        "attributes": [
            {"name": "Crossing", "value": 96},
            {"name": "Passing", "value": 94},
            {"name": "Vision", "value": 93},
            {"name": "Free Kicks", "value": 88},
            {"name": "Defending", "value": 78},
            {"name": "Pace", "value": 82},
        ],
    },
    {
        "id": 6,
        "name": "Robert sanchez",
        "club": "chelsea",
        "league": "Ligue 1",
        "nationality": "brazilian",
        "position": "Goalkeeper",
        "age": 26,
        "jersey": 9,
        "foot": "Right",
       
        "goals": 0,
        "assists": 0,
        "appearances": 34,
        "minutes": 3060,
        "pass_accuracy": 78,
        "rating": 8.5,
        "bio": (
            "One of the finest goalkeepers in the world. Donnarumma's "
            "commanding presence, lightning reflexes, and ability to "
            "dominate his penalty area make him the undisputed first "
            "choice for both PSG and Italy."
        ),
        "attributes": [
            {"name": "Reflexes", "value": 93},
            {"name": "Positioning", "value": 91},
            {"name": "Aerial Ability", "value": 90},
            {"name": "Shot Stopping", "value": 94},
            {"name": "Distribution", "value": 82},
            {"name": "Command of Area", "value": 88},
        ],
    },
]


def _enrich(player):
    """Add computed fields to a player dict."""
    g = player["goals"]
    a = player["appearances"]
    player["goals_per_game"] = f"{g/a:.2f}" if a else "0.00"
    return player


TEAMS = [
    {"name": "Chelsea",     "country": "England",   "titles": 36, },
    {"name": "Manchester City", "country": "England", "titles": 9,  },
    {"name": "FC Barcelona",    "country": "Spain",   "titles": 27, },
    {"name": "Bayern Munich",   "country": "Germany", "titles": 33, },
]


def home(request):
    total_goals = sum(p["goals"] for p in PLAYERS)
    top = max(PLAYERS, key=lambda p: p["goals"])
    featured = PLAYERS[:3]
    return render(request, "home.html", {
        "total_players": len(PLAYERS),
        "total_goals": total_goals,
        "top_scorer": top,
        "featured": featured,
        "teams": TEAMS,
    })


def player_list(request):
    return render(request, "player_list.html", {"players": PLAYERS})


def player_detail(request, player_id):
    player = next((p for p in PLAYERS if p["id"] == player_id), None)
    if player is None:
        from django.http import Http404
        raise Http404("Player not found")
    player = _enrich(dict(player))
    return render(request, "player_detail.html", {"player": player})
