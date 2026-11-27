from django.shortcuts import render

# Placeholder data until the Category model is introduced in the next phase.
# Keeping it in the view now shows how the template will consume database data
# later without hardcoding every card in HTML.
CATEGORIES = [
    {
        "name": "Food",
        "icon": "🍜",
        "description": "Warm, inviting spaces for restaurants, bakeries, and local food producers.",
        "example": "Cafés · Bakeries · Street food",
    },
    {
        "name": "Clothing",
        "icon": "👗",
        "description": "Modern boutiques with flexible rails, shelves, and mannequin displays.",
        "example": "Boutiques · Tailors · Fashion",
    },
    {
        "name": "Handicraft",
        "icon": "🏺",
        "description": "Gallery-style rooms that let handmade products and stories stand out.",
        "example": "Pottery · Weaving · Woodcraft",
    },
]


def home(request):
    """Render the public landing page."""
    return render(request, "home.html", {"categories": CATEGORIES})
