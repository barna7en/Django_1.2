from django.shortcuts import render, get_object_or_404
from django.http import Http404

# Static recipe data (in a real project you'd use a database model)
recipes_data = [
    {
        'id': 1,
        'name': 'Pasta Carbonara',
        'description': 'Classic Italian pasta dish.',
        'ingredients': [
            {'name': 'spaghetti', 'quantity': 100, 'unit': 'g'},
            {'name': 'eggs', 'quantity': 2, 'unit': 'pcs'},
            {'name': 'pecorino cheese', 'quantity': 50, 'unit': 'g'},
            {'name': 'guanciale', 'quantity': 50, 'unit': 'g'},
        ]
    },
    {
        'id': 2,
        'name': 'Pancakes',
        'description': 'Fluffy breakfast pancakes.',
        'ingredients': [
            {'name': 'flour', 'quantity': 150, 'unit': 'g'},
            {'name': 'milk', 'quantity': 200, 'unit': 'ml'},
            {'name': 'eggs', 'quantity': 2, 'unit': 'pcs'},
            {'name': 'sugar', 'quantity': 20, 'unit': 'g'},
        ]
    },
]

def recipe_list(request):
    """Display all recipes."""
    context = {
        'recipes': recipes_data
    }
    return render(request, 'recipes/recipe_list.html', context)

def recipe_detail(request, recipe_id):
    """Display a single recipe. If 'servings' is in GET parameters,
       multiply ingredient quantities accordingly."""
    # Find the recipe by id
    selected = None
    for r in recipes_data:
        if r['id'] == recipe_id:
            selected = r
            break
    if not selected:
        raise Http404("Recipe not found")

    # Get servings from query string, default to 1
    servings = request.GET.get('servings')
    if servings:
        try:
            servings = int(servings)
        except ValueError:
            servings = 1
    else:
        servings = 1

    # Adjust ingredient quantities
    adjusted_ingredients = []
    for ing in selected['ingredients']:
        adjusted = ing.copy()
        adjusted['quantity'] = ing['quantity'] * servings
        adjusted_ingredients.append(adjusted)

    context = {
        'recipe': selected,
        'servings': servings,
        'ingredients': adjusted_ingredients,
    }
    return render(request, 'recipes/recipe_detail.html', context)