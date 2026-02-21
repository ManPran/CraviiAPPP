from django.contrib.auth import authenticate, login, logout
from django.db.models import Count, Q
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from .models import Recipe, Ingredient, DietaryTag, Allergen

@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    return Response({"status": "ok", "message": "Django is running!"})

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        return Response({'msg': True})
    else:
        return Response({'msg': False, 'error': 'Invalid credentials'}, status=400)

@api_view(['GET'])
def logout_view(request):
    logout(request)
    return Response({'msg': True})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def search_recipes_view(request):
    data = request.data
    
    # Extract lists, handling potential empty/None values
    ingredients_list = data.get('ingredients', [])
    dietary_tags_list = data.get('dietary_tag', [])
    allergens_list = data.get('allergen', [])
    
    # Start with all recipes
    queryset = Recipe.objects.all()
    
    # 1. Filter by Dietary Tags (Must have ALL provided tags)
    if dietary_tags_list:
        # Filter where tags name is in the list. 
        # But we need recipes that have ALL of them.
        # A simple __in lookup gives recipes having ANY.
        # So we iterate and filter for each tag.
        for tag_name in dietary_tags_list:
            if tag_name:
                queryset = queryset.filter(dietary_tags__name__iexact=tag_name)
    
    # 2. Filter by Allergens (Must NOT have ANY provided allergens)
    if allergens_list:
        queryset = queryset.exclude(allergens__name__in=allergens_list)
        
    # 3. Filter/Rank by Ingredients (Closest match)
    if ingredients_list:
        # We want recipes that contain at least one of the ingredients
        # And we want to order them by how many ingredients match
        # Clean list
        valid_ingredients = [i for i in ingredients_list if i]
        
        if valid_ingredients:
            # Annotate with a count of matching ingredients
            queryset = queryset.filter(
                ingredients__name__in=valid_ingredients
            ).annotate(
                match_count=Count('ingredients', filter=Q(ingredients__name__in=valid_ingredients))
            ).order_by('-match_count')
    
    # Serialize results
    results = []
    # Use distinct because filtering by ManyToMany can return duplicates
    for recipe in queryset.distinct():
        results.append({
            'name': recipe.name,
            'short_description': recipe.short_description
        })
        
    return Response(results)
