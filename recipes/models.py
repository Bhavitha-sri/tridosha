from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from diet_recommendations.models import Food


class RecipeTag(models.Model):
    """Tags for categorizing recipes"""
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    
    TAG_TYPE_CHOICES = [
        ('dosha', 'Dosha Balancing'),
        ('season', 'Seasonal'),
        ('property', 'Ayurvedic Property'),
        ('diet', 'Dietary Type'),
        ('meal', 'Meal Type'),
        ('prep', 'Preparation Style'),
    ]
    tag_type = models.CharField(max_length=10, choices=TAG_TYPE_CHOICES)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['tag_type', 'name']


class Recipe(models.Model):
    """Recipe with Ayurvedic properties"""
    name = models.CharField(max_length=200)
    description = models.TextField(help_text="Brief description for beginners")
    
    # Timing
    prep_time_minutes = models.IntegerField(validators=[MinValueValidator(0)])
    cook_time_minutes = models.IntegerField(validators=[MinValueValidator(0)])
    servings = models.IntegerField(default=4, validators=[MinValueValidator(1)])
    
    # Recipe content
    ingredients = models.TextField(help_text="One ingredient per line with quantity")
    instructions = models.TextField(help_text="Step-by-step instructions")
    
    # Nutritional info (optional)
    calories_per_serving = models.IntegerField(null=True, blank=True)
    
    # Dosha effects (calculated from ingredients or manually set)
    DOSHA_EFFECT_CHOICES = [
        ('balances', 'Balances'),
        ('increases', 'May Increase'),
        ('neutral', 'Neutral'),
    ]
    vata_effect = models.CharField(max_length=10, choices=DOSHA_EFFECT_CHOICES, default='neutral')
    pitta_effect = models.CharField(max_length=10, choices=DOSHA_EFFECT_CHOICES, default='neutral')
    kapha_effect = models.CharField(max_length=10, choices=DOSHA_EFFECT_CHOICES, default='neutral')
    
    # Properties
    ENERGY_CHOICES = [
        ('heating', 'Heating'),
        ('cooling', 'Cooling'),
        ('neutral', 'Neutral'),
    ]
    energy = models.CharField(max_length=10, choices=ENERGY_CHOICES, default='neutral')
    
    is_vegetarian = models.BooleanField(default=True)
    is_vegan = models.BooleanField(default=False)
    is_gluten_free = models.BooleanField(default=False)
    is_dairy_free = models.BooleanField(default=False)
    
    # Digestibility
    DIGESTIBILITY_CHOICES = [
        ('easy', 'Easy - Light and quick to digest'),
        ('moderate', 'Moderate'),
        ('heavy', 'Heavy - Takes longer to digest'),
    ]
    digestibility = models.CharField(max_length=10, choices=DIGESTIBILITY_CHOICES, default='moderate')
    
    # Cuisine & meal type
    CUISINE_CHOICES = [
        ('indian', 'Indian'),
        ('south_indian', 'South Indian'),
        ('north_indian', 'North Indian'),
        ('ayurvedic', 'Traditional Ayurvedic'),
        ('fusion', 'Fusion'),
    ]
    cuisine = models.CharField(max_length=20, choices=CUISINE_CHOICES, default='indian')
    
    MEAL_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snack', 'Snack'),
    ]
    meal_type = models.CharField(max_length=10, choices=MEAL_CHOICES)
    
    # Tags
    tags = models.ManyToManyField(RecipeTag, blank=True, related_name='recipes')
    
    # Image
    image = models.ImageField(upload_to='recipes/', blank=True, null=True)
    
    # Seasonal suitability
    good_for_spring = models.BooleanField(default=True)
    good_for_summer = models.BooleanField(default=True)
    good_for_monsoon = models.BooleanField(default=True)
    good_for_autumn = models.BooleanField(default=True)
    good_for_winter = models.BooleanField(default=True)
    
    # Tips
    ayurvedic_notes = models.TextField(blank=True, help_text="Ayurvedic wisdom for beginners")
    chef_tips = models.TextField(blank=True)
    
    # Meta
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='created_recipes')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Popularity
    view_count = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name
    
    @property
    def total_time_minutes(self):
        return self.prep_time_minutes + self.cook_time_minutes


class RecipeIngredient(models.Model):
    """Linking recipes to foods for dosha calculation"""
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='recipe_ingredients')
    food = models.ForeignKey(Food, on_delete=models.CASCADE)
    quantity = models.CharField(max_length=100, help_text="e.g., '1 cup', '2 tablespoons'")
    is_main_ingredient = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.recipe.name} - {self.food.name}"


class RecipeFavorite(models.Model):
    """User's favorite recipes"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorite_recipes')
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'recipe']
    
    def __str__(self):
        return f"{self.user.username} ♥ {self.recipe.name}"


class RecipeReview(models.Model):
    """User reviews and ratings"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='reviews')
    
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)
    
    # Did it help with dosha balance?
    was_helpful = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['user', 'recipe']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.recipe.name} ({self.rating}⭐)"
