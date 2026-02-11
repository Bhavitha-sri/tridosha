from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from dosha_assessment.models import QuestionCategory, Question, QuestionOption
from diet_recommendations.models import Food, GuidelineTemplate
from recipes.models import RecipeTag, Recipe, RecipeIngredient
from seasonal_guidance.models import SeasonalGuidance, DailyRoutine
from shopping.models import PantryStaple
from datetime import time


class Command(BaseCommand):
    help = 'Populate database with Ayurvedic sample data for beginners'

    def handle(self, *args, **options):
        self.stdout.write('Starting data population...')
        
        # Create sample data
        self.create_question_categories()
        self.create_dosha_questions()
        self.create_foods()
        self.create_guidelines()
        self.create_recipe_tags()
        self.create_sample_recipes()
        self.create_seasonal_guidance()
        self.create_daily_routines()
        self.create_pantry_staples()
        
        self.stdout.write(self.style.SUCCESS('Successfully populated database with sample data!'))

    def create_question_categories(self):
        self.stdout.write('Creating question categories...')
        categories = [
            ('Body Type', 'Physical characteristics', 1),
            ('Digestion', 'Digestive patterns and appetite', 2),
            ('Mental Traits', 'Emotional and mental tendencies', 3),
            ('Sleep', 'Sleep patterns', 4),
            ('Lifestyle', 'Daily habits and preferences', 5),
        ]
        for name, desc, order in categories:
            QuestionCategory.objects.get_or_create(name=name, defaults={'description': desc, 'order': order})

    def create_dosha_questions(self):
        self.stdout.write('Creating dosha assessment questions...')
        
        # Body Type Questions
        body_cat = QuestionCategory.objects.get(name='Body Type')
        
        q1, _ = Question.objects.get_or_create(
            category=body_cat,
            text="What is your body frame?",
            defaults={
                'explanation': "This helps us understand your natural body constitution",
                'order': 1,
                'vata_weight': 1.0,
                'pitta_weight': 1.0,
                'kapha_weight': 1.0
            }
        )
        QuestionOption.objects.get_or_create(question=q1, order=1, defaults={
            'text': 'Thin, light frame - I have difficulty gaining weight',
            'vata_tendency': 5, 'pitta_tendency': 1, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q1, order=2, defaults={
            'text': 'Medium build - I maintain weight easily',
            'vata_tendency': 1, 'pitta_tendency': 5, 'kapha_tendency': 1
        })
        QuestionOption.objects.get_or_create(question=q1, order=3, defaults={
            'text': 'Heavy, solid frame - I gain weight easily',
            'vata_tendency': 0, 'pitta_tendency': 1, 'kapha_tendency': 5
        })
        
        q2, _ = Question.objects.get_or_create(
            category=body_cat,
            text="How would you describe your skin?",
            defaults={
                'explanation': "Skin type reveals your dosha constitution",
                'order': 2,
                'vata_weight': 1.0,
                'pitta_weight': 1.0,
                'kapha_weight': 1.0
            }
        )
        QuestionOption.objects.get_or_create(question=q2, order=1, defaults={
            'text': 'Dry, rough, thin - prone to cracks',
            'vata_tendency': 5, 'pitta_tendency': 0, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q2, order=2, defaults={
            'text': 'Warm, sensitive, prone to rashes or redness',
            'vata_tendency': 0, 'pitta_tendency': 5, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q2, order=3, defaults={
            'text': 'Soft, smooth, oily - well-moisturized',
            'vata_tendency': 0, 'pitta_tendency': 0, 'kapha_tendency': 5
        })
        
        # Digestion Questions
        dig_cat = QuestionCategory.objects.get(name='Digestion')
        
        q3, _ = Question.objects.get_or_create(
            category=dig_cat,
            text="How is your appetite?",
            defaults={
                'explanation': "Digestive fire (Agni) varies by dosha",
                'order': 1,
                'vata_weight': 1.0,
                'pitta_weight': 1.0,
                'kapha_weight': 1.0
            }
        )
        QuestionOption.objects.get_or_create(question=q3, order=1, defaults={
            'text': 'Variable - sometimes hungry, sometimes not',
            'vata_tendency': 5, 'pitta_tendency': 0, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q3, order=2, defaults={
            'text': 'Strong - I get very hungry and cannot skip meals',
            'vata_tendency': 0, 'pitta_tendency': 5, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q3, order=3, defaults={
            'text': 'Low - can easily skip meals without discomfort',
            'vata_tendency': 0, 'pitta_tendency': 0, 'kapha_tendency': 5
        })
        
        q4, _ = Question.objects.get_or_create(
            category=dig_cat,
            text="What digestive issues do you commonly face?",
            defaults={
                'explanation': "Common digestive patterns reveal dosha imbalances",
                'order': 2,
                'vata_weight': 1.0,
                'pitta_weight': 1.0,
                'kapha_weight': 1.0
            }
        )
        QuestionOption.objects.get_or_create(question=q4, order=1, defaults={
            'text': 'Gas, bloating, constipation',
            'vata_tendency': 5, 'pitta_tendency': 0, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q4, order=2, defaults={
            'text': 'Acidity, heartburn, loose stools',
            'vata_tendency': 0, 'pitta_tendency': 5, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q4, order=3, defaults={
            'text': 'Slow digestion, heaviness, sluggishness',
            'vata_tendency': 0, 'pitta_tendency': 0, 'kapha_tendency': 5
        })
       
        # Mental Traits
        mental_cat = QuestionCategory.objects.get(name='Mental Traits')
        
        q5, _ = Question.objects.get_or_create(
            category=mental_cat,
            text="How do you typically respond to stress?",
            defaults={
                'explanation': "Mental and emotional patterns reflect your dosha",
                'order': 1,
                'vata_weight': 1.0,
                'pitta_weight': 1.0,
                'kapha_weight': 1.0
            }
        )
        QuestionOption.objects.get_or_create(question=q5, order=1, defaults={
            'text': 'Anxiety, worry, nervousness',
            'vata_tendency': 5, 'pitta_tendency': 0, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q5, order=2, defaults={
            'text': 'Anger, irritability, frustration',
            'vata_tendency': 0, 'pitta_tendency': 5, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q5, order=3, defaults={
            'text': 'Withdrawal, lethargy, comfort eating',
            'vata_tendency': 0, 'pitta_tendency': 0, 'kapha_tendency': 5
        })
        
        # Sleep Questions
        sleep_cat = QuestionCategory.objects.get(name='Sleep')
        
        q6, _ = Question.objects.get_or_create(
            category=sleep_cat,
            text="How would you describe your sleep?",
            defaults={
                'explanation': "Sleep quality indicates dosha balance",
                'order': 1,
                'vata_weight': 1.0,
                'pitta_weight': 1.0,
                'kapha_weight': 1.0
            }
        )
        QuestionOption.objects.get_or_create(question=q6, order=1, defaults={
            'text': 'Light and interrupted - I wake up easily',
            'vata_tendency': 5, 'pitta_tendency': 0, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q6, order=2, defaults={
            'text': 'Moderate - generally good but can have vivid dreams',
            'vata_tendency': 0, 'pitta_tendency': 5, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q6, order=3, defaults={
            'text': 'Deep and long - I sleep heavily and love sleeping',
            'vata_tendency': 0, 'pitta_tendency': 0, 'kapha_tendency': 5
        })
        
        # Lifestyle
        lifestyle_cat = QuestionCategory.objects.get(name='Lifestyle')
        
        q7, _ = Question.objects.get_or_create(
            category=lifestyle_cat,
            text="What is your energy level like during the day?",
            defaults={
                'explanation': "Energy patterns reveal your constitution",
                'order': 1,
                'vata_weight': 1.0,
                'pitta_weight': 1.0,
                'kapha_weight': 1.0
            }
        )
        QuestionOption.objects.get_or_create(question=q7, order=1, defaults={
            'text': 'Fluctuating - bursts of activity followed by fatigue',
            'vata_tendency': 5, 'pitta_tendency': 0, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q7, order=2, defaults={
            'text': 'High and consistent - I am very active',
            'vata_tendency': 0, 'pitta_tendency': 5, 'kapha_tendency': 0
        })
        QuestionOption.objects.get_or_create(question=q7, order=3, defaults={
            'text': 'Steady but low - I prefer a slow, relaxed pace',
            'vata_tendency': 0, 'pitta_tendency': 0, 'kapha_tendency': 5
        })
        
        self.stdout.write(self.style.SUCCESS('Created dosha questions!'))

    def create_foods(self):
        self.stdout.write('Creating food database...')
        
        foods_data = [
            # Grains
            ('Rice (Basmati)', '', 'grains', 1, 1, -1, 'sweet', None, 'cooling', 'easy'),
            ('Wheat', '', 'grains', -1, 0, 1, 'sweet', None, 'cooling', 'moderate'),
            ('Quinoa', '', 'grains', 0, -1, -1, 'sweet', None, 'cooling', 'easy'),
            ('Oats', '', 'grains', 0, 0, -1, 'sweet', None, 'cooling', 'easy'),
            
            # Vegetables
            ('Spinach', 'Palak', 'vegetables', 0, 0, -1, 'bitter', 'astringent', 'cooling', 'easy'),
            ('Carrot', 'Gajar', 'vegetables', -1, 0, 0, 'sweet', None, 'neutral', 'easy'),
            ('Cucumber', 'Kheera', 'vegetables', 0, -1, -1, 'sweet', 'astringent', 'cooling', 'easy'),
            ('Tomato', 'Tamatar', 'vegetables', 0, 1, 0, 'sour', 'sweet', 'heating', 'moderate'),
            ('Ginger', 'Adrak', 'vegetables', -1, 0, -1, 'pungent', 'sweet', 'heating', 'easy'),
            
            # Fruits
            ('Banana', 'Kela', 'fruits', -1, 0, 1, 'sweet', 'astringent', 'cooling', 'moderate'),
            ('Apple', 'Seb', 'fruits', -1, -1, 0, 'sweet', 'astringent', 'cooling', 'easy'),
            ('Mango (ripe)', 'Aam', 'fruits', 0, 1, 1, 'sweet', None, 'heating', 'moderate'),
            ('Pomegranate', 'Anar', 'fruits', 0, -1, -1, 'sweet', 'astringent', 'cooling', 'easy'),
            
            # Legumes
            ('Mung Dal', 'Moong', 'legumes', 0, -1, -1, 'sweet', 'astringent', 'cooling', 'easy'),
            ('Chickpeas', 'Chana', 'legumes', 1, 0, 0, 'sweet', 'astringent', 'neutral', 'heavy'),
            ('Red Lentils', 'Masoor', 'legumes', 0, 1, 0, 'sweet', 'astringent', 'heating', 'moderate'),
            
            # Dairy
            ('Ghee', '', 'dairy', -2, 0, 1, 'sweet', None, 'cooling', 'moderate'),
            ('Milk (warm)', 'Doodh', 'dairy', -1, 0, 1, 'sweet', None, 'cooling', 'heavy'),
            ('Yogurt (fresh)', 'Dahi', 'dairy', -1, 1, 1, 'sour', None, 'heating', 'heavy'),
            
            # Spices
            ('Cumin', 'Jeera', 'spices', -1, -1, -1, 'pungent', 'bitter', 'cooling', 'easy'),
            ('Coriander', 'Dhania', 'spices', 0, -1, 0, 'sweet', 'bitter', 'cooling', 'easy'),
            ('Turmeric', 'Haldi', 'spices', 0, 0, -1, 'bitter', 'pungent', 'heating', 'easy'),
            ('Black Pepper', 'Kali Mirch', 'spices', -1, 1, -2, 'pungent', None, 'heating', 'easy'),
            ('Cardamom', 'Elaichi', 'spices', -1, 0, -1, 'sweet', 'pungent', 'cooling', 'easy'),
            ('Cinnamon', 'Dalchini', 'spices', -1, 0, -1, 'pungent', 'sweet', 'heating', 'easy'),
            
            # Oils
            ('Sesame Oil', 'Til ka Tel', 'oils_fats', -2, 1, 0, 'sweet', None, 'heating', 'moderate'),
            ('Coconut Oil', 'Nariyal ka Tel', 'oils_fats', 1, -1, 0, 'sweet', None, 'cooling', 'moderate'),
            
            # Nuts & Seeds
            ('Almonds (soaked)', 'Badam', 'nuts_seeds', -1, 1, 0, 'sweet', None, 'heating', 'heavy'),
            ('Walnuts', 'Akhrot', 'nuts_seeds', 0, 1, 0, 'sweet', 'astringent', 'heating', 'heavy'),
            ('Pumpkin Seeds', '', 'nuts_seeds', 0, 0, -1, 'sweet', None, 'neutral', 'moderate'),
            
            # Sweeteners
            ('Honey (raw)', 'Shahad', 'sweeteners', 0, -1, -2, 'sweet', 'astringent', 'heating', 'easy'),
            ('Jaggery', 'Gur', 'sweeteners', -1, 0, 1, 'sweet', None, 'heating', 'moderate'),
        ]
        
        for name, sanskrit, group, vata, pitta, kapha, taste1, taste2, energy, digest in foods_data:
            Food.objects.get_or_create(
                name=name,
                defaults={
                    'name_sanskrit': sanskrit,
                    'food_group': group,
                    'vata_effect': vata,
                    'pitta_effect': pitta,
                    'kapha_effect': kapha,
                    'primary_taste': taste1,
                    'secondary_taste': taste2,
                    'energy': energy,
                    'digestibility': digest,
                    'description': f"A nutritious {group.replace('_', ' ')} commonly used in Ayurvedic cooking"
                }
            )
        
        self.stdout.write(self.style.SUCCESS(f'Created {len(foods_data)} foods!'))

    def create_guidelines(self):
        self.stdout.write('Creating dietary guidelines...')
        
        GuidelineTemplate.objects.get_or_create(
            dosha='vata',
            defaults={
                'breakfast_time': time(7, 30),
                'lunch_time': time(12, 30),
                'dinner_time': time(18, 30),
                'breakfast_description': 'Warm, nourishing foods like oatmeal with ghee, warm milk, or cooked fruits',
                'lunch_description': 'Largest meal with grains, cooked vegetables, dal, and ghee. Warm and well-spiced',
                'dinner_description': 'Light, warm, soupy meals. Avoid raw foods in the evening',
                'meal_size_guidance': 'Regular meals at consistent times. Never skip meals. Favor warm, moist, grounding foods',
                'eating_habits_tips': 'Eat in a calm environment. Chew food well. Avoid eating while anxious or rushed',
                'water_intake_guidance': 'Sip warm water throughout the day. Avoid ice-cold beverages'
            }
        )
        
        GuidelineTemplate.objects.get_or_create(
            dosha='pitta',
            defaults={
                'breakfast_time': time(7, 0),
                'lunch_time': time(12, 0),
                'dinner_time': time(19, 0),
                'breakfast_description': 'Cool or room temperature foods. Fresh fruits, coconut, soaked almonds',
                'lunch_description': 'Moderate portions with cooling foods. Include sweet, bitter tastes. Avoid excessive spices',
                'dinner_description': 'Light meal before 7 PM. Cool or room temperature. Salads are fine',
                'meal_size_guidance': 'Moderate portions at regular times. Avoid overeating. Include cooling foods',
                'eating_habits_tips': 'Eat without rush or competition. Let go of perfectionism about diet',
                'water_intake_guidance': 'Room temperature or cool water. Coconut water is excellent'
            }
        )
        
        GuidelineTemplate.objects.get_or_create(
            dosha='kapha',
            defaults={
                'breakfast_time': time(7, 0),
                'lunch_time': time(11, 30),
                'dinner_time': time(18, 0),
                'breakfast_description': 'Light or skip if not hungry. Warm spiced tea, fresh fruits, or light grains',
                'lunch_description': 'Main meal with warming spices, light grains, and plenty of vegetables',
                'dinner_description': 'Very light, early dinner. Soups or steamed vegetables. Avoid heavy foods',
                'meal_size_guidance': 'Smaller portions, lighter foods. Favor pungent, bitter, astringent tastes',
                'eating_habits_tips': 'Eat only when truly hungry. Avoid emotional eating. Stay active after meals',
                'water_intake_guidance': 'Warm water or ginger tea. Avoid cold drinks. Drink sparingly with meals'
            }
        )
        
        self.stdout.write(self.style.SUCCESS('Created dietary guidelines!'))

    def create_recipe_tags(self):
        self.stdout.write('Creating recipe tags...')
        
        tags_data = [
            ('Vata Balancing', 'Balances Vata dosha', 'dosha'),
            ('Pitta Balancing', 'Balances Pitta dosha', 'dosha'),
            ('Kapha Balancing', 'Balances Kapha dosha', 'dosha'),
            ('Easy to Digest', 'Light on digestion', 'property'),
            ('Warming', 'Heating energy', 'property'),
            ('Cooling', 'Cooling energy', 'property'),
            ('Quick Recipe', 'Under 30 minutes', 'prep'),
            ('One Pot', 'Simple preparation', 'prep'),
        ]
        
        for name, desc, tag_type in tags_data:
            RecipeTag.objects.get_or_create(name=name, defaults={'description': desc, 'tag_type': tag_type})
        
        self.stdout.write(self.style.SUCCESS('Created recipe tags!'))

    def create_sample_recipes(self):
        self.stdout.write('Clearing and creating sample recipes...')
        RecipeIngredient.objects.all().delete()
        Recipe.objects.all().delete()
        
        # Helper to get tags
        def get_tags(tag_names):
            return RecipeTag.objects.filter(name__in=tag_names)

        # Helper to add ingredient
        def add_ing(recipe, food_name, qty, is_main=False):
            try:
                food = Food.objects.get(name=food_name)
                RecipeIngredient.objects.get_or_create(
                    recipe=recipe, food=food,
                    defaults={'quantity': qty, 'is_main_ingredient': is_main}
                )
            except Food.DoesNotExist:
                self.stdout.write(self.style.WARNING(f'Food "{food_name}" not found!'))

        # 1. Vata Balancing Recipes
        # Breakfast
        vata_bf1, _ = Recipe.objects.get_or_create(
            name='Warm Spiced Oatmeal',
            defaults={
                'description': 'Nourishing warm oats with cinnamon and soaked almonds',
                'prep_time_minutes': 5, 'cook_time_minutes': 10, 'servings': 1,
                'meal_type': 'breakfast', 'cuisine': 'ayurvedic',
                'vata_effect': 'balances', 'pitta_effect': 'neutral', 'kapha_effect': 'increases',
                'energy': 'heating', 'digestibility': 'easy',
                'ingredients': "1/2 cup oats\n1 cup warm milk\n1/2 tsp cinnamon\n5 soaked almonds",
                'instructions': "1. Cook oats in milk.\n2. Add spices.\n3. Top with almonds.",
                'calories_per_serving': 250
            }
        )
        vata_bf1.tags.set(get_tags(['Vata Balancing', 'Warming', 'Quick Recipe']))
        add_ing(vata_bf1, 'Oats', '1/2 cup', True)
        add_ing(vata_bf1, 'Milk (warm)', '1 cup')
        add_ing(vata_bf1, 'Cinnamon', '1/2 tsp')
        add_ing(vata_bf1, 'Almonds (soaked)', '5')

        # Lunch
        vata_lunch1, _ = Recipe.objects.get_or_create(
            name='Sweet Potato and Mung Dal Soup',
            defaults={
                'description': 'Grounding and warming soup for Vata',
                'prep_time_minutes': 15, 'cook_time_minutes': 25, 'servings': 2,
                'meal_type': 'lunch', 'cuisine': 'ayurvedic',
                'vata_effect': 'balances', 'pitta_effect': 'neutral', 'kapha_effect': 'neutral',
                'energy': 'heating', 'digestibility': 'easy',
                'ingredients': "1 cup mung dal\n1 large sweet potato\n1 tsp ginger\n1/2 tsp turmeric\n1 tbsp ghee",
                'instructions': "1. Sauté ginger in ghee.\n2. Add dal and cubed sweet potato.\n3. Add water and spices.\n4. Simmer until soft.",
                'calories_per_serving': 350
            }
        )
        vata_lunch1.tags.set(get_tags(['Vata Balancing', 'Warming', 'One Pot']))
        add_ing(vata_lunch1, 'Mung Dal', '1 cup', True)
        add_ing(vata_lunch1, 'Ginger', '1 tsp')
        add_ing(vata_lunch1, 'Turmeric', '1/2 tsp')
        add_ing(vata_lunch1, 'Ghee', '1 tbsp')

        # Dinner
        vata_dinner1, _ = Recipe.objects.get_or_create(
            name='Butternut Squash Risotto (Ayurvedic)',
            defaults={
                'description': 'Creamy, warm, and grounding dinner',
                'prep_time_minutes': 10, 'cook_time_minutes': 30, 'servings': 2,
                'meal_type': 'dinner', 'cuisine': 'fusion',
                'vata_effect': 'balances', 'pitta_effect': 'neutral', 'kapha_effect': 'increases',
                'energy': 'heating', 'digestibility': 'moderate',
                'ingredients': "1 cup basmati rice\n2 cups butternut squash puree\n1 tbsp ghee\n1/2 tsp nutmeg",
                'instructions': "1. Sauté rice in ghee.\n2. Gradually add warm water and squash puree.\n3. Stir until creamy.",
                'calories_per_serving': 400
            }
        )
        vata_dinner1.tags.set(get_tags(['Vata Balancing', 'Warming']))
        add_ing(vata_dinner1, 'Rice (Basmati)', '1 cup', True)
        add_ing(vata_dinner1, 'Ghee', '1 tbsp')

        # 2. Pitta Balancing Recipes
        # Breakfast
        pitta_bf1, _ = Recipe.objects.get_or_create(
            name='Coconut and Berry Smoothie Bowl',
            defaults={
                'description': 'Cooling breakfast for hot Pitta types',
                'prep_time_minutes': 10, 'cook_time_minutes': 0, 'servings': 1,
                'meal_type': 'breakfast', 'cuisine': 'fusion',
                'vata_effect': 'neutral', 'pitta_effect': 'balances', 'kapha_effect': 'neutral',
                'energy': 'cooling', 'digestibility': 'easy',
                'ingredients': "1 cup coconut milk\n1/2 cup blueberries\n1 tbsp shredded coconut\n1 tsp maple syrup",
                'instructions': "1. Blend milk and berries.\n2. Top with coconut and syrup.",
                'calories_per_serving': 280
            }
        )
        pitta_bf1.tags.set(get_tags(['Pitta Balancing', 'Cooling', 'Quick Recipe']))
        add_ing(pitta_bf1, 'Coconut Oil', '1 tbsp') # Using as proxy for coconut milk/shredded

        # Lunch
        pitta_lunch1, _ = Recipe.objects.get_or_create(
            name='Mung Bean Salad with Cucumber',
            defaults={
                'description': 'Refreshing and light protein-rich lunch',
                'prep_time_minutes': 15, 'cook_time_minutes': 20, 'servings': 2,
                'meal_type': 'lunch', 'cuisine': 'ayurvedic',
                'vata_effect': 'neutral', 'pitta_effect': 'balances', 'kapha_effect': 'neutral',
                'energy': 'cooling', 'digestibility': 'easy',
                'ingredients': "1 cup cooked mung beans\n1 cucumber, diced\nFresh coriander\nLime juice\n1 tsp fennel powder",
                'instructions': "1. Mix beans and cucumber.\n2. Toss with lime, coriander, and fennel.",
                'calories_per_serving': 300
            }
        )
        pitta_lunch1.tags.set(get_tags(['Pitta Balancing', 'Cooling']))
        add_ing(pitta_lunch1, 'Mung Dal', '1 cup', True) # Proxy for mung beans
        add_ing(pitta_lunch1, 'Cucumber', '1')
        add_ing(pitta_lunch1, 'Coriander', '1 bunch')

        # Dinner
        pitta_dinner1, _ = Recipe.objects.get_or_create(
            name='Steamed Basmati with Cooling Greens',
            defaults={
                'description': 'Simple, cooling dinner for Pitta',
                'prep_time_minutes': 10, 'cook_time_minutes': 15, 'servings': 1,
                'meal_type': 'dinner', 'cuisine': 'indian',
                'vata_effect': 'neutral', 'pitta_effect': 'balances', 'kapha_effect': 'neutral',
                'energy': 'cooling', 'digestibility': 'easy',
                'ingredients': "1 cup basmati rice\n2 cups spinach\n1 tbsp coconut oil\n1/2 tsp cumin",
                'instructions': "1. Cook rice.\n2. Sauté spinach briefly with cumin in coconut oil.",
                'calories_per_serving': 320
            }
        )
        pitta_dinner1.tags.set(get_tags(['Pitta Balancing', 'Cooling', 'Easy to Digest']))
        add_ing(pitta_dinner1, 'Rice (Basmati)', '1 cup', True)
        add_ing(pitta_dinner1, 'Spinach', '2 cups')
        add_ing(pitta_dinner1, 'Coconut Oil', '1 tbsp')
        add_ing(pitta_dinner1, 'Cumin', '1/2 tsp')

        # 3. Kapha Balancing Recipes
        # Breakfast
        kapha_bf1, _ = Recipe.objects.get_or_create(
            name='Baked Apple with Spices',
            defaults={
                'description': 'Light, warming breakfast for Kapha',
                'prep_time_minutes': 5, 'cook_time_minutes': 15, 'servings': 1,
                'meal_type': 'breakfast', 'cuisine': 'fusion',
                'vata_effect': 'increases', 'pitta_effect': 'neutral', 'kapha_effect': 'balances',
                'energy': 'heating', 'digestibility': 'easy',
                'ingredients': "1 apple, sliced\n1/4 tsp black pepper\n1/2 tsp cinnamon\n1 tsp honey (add after cooking)",
                'instructions': "1. Bake apple slices with cinnamon and pepper.\n2. Drizzle with honey before serving.",
                'calories_per_serving': 120
            }
        )
        kapha_bf1.tags.set(get_tags(['Kapha Balancing', 'Warming', 'Quick Recipe']))
        add_ing(kapha_bf1, 'Apple', '1', True)
        add_ing(kapha_bf1, 'Black Pepper', '1/4 tsp')
        add_ing(kapha_bf1, 'Cinnamon', '1/2 tsp')
        add_ing(kapha_bf1, 'Honey (raw)', '1 tsp')

        # Lunch
        kapha_lunch1, _ = Recipe.objects.get_or_create(
            name='Spicy Chickpea and Kale Stir-fry',
            defaults={
                'description': 'Energizing and light meal for Kapha',
                'prep_time_minutes': 10, 'cook_time_minutes': 15, 'servings': 1,
                'meal_type': 'lunch', 'cuisine': 'fusion',
                'vata_effect': 'increases', 'pitta_effect': 'increases', 'kapha_effect': 'balances',
                'energy': 'heating', 'digestibility': 'moderate',
                'ingredients': "1 cup chickpeas\n2 cups kale\n1 tsp black pepper\n1/2 tsp turmeric\n1 tsp ginger",
                'instructions': "1. Sauté ginger and spices.\n2. Add chickpeas and kale.\n3. Stir-fry until kale is wilted.",
                'calories_per_serving': 310
            }
        )
        kapha_lunch1.tags.set(get_tags(['Kapha Balancing', 'Warming']))
        add_ing(kapha_lunch1, 'Chickpeas', '1 cup', True)
        add_ing(kapha_lunch1, 'Black Pepper', '1 tsp')
        add_ing(kapha_lunch1, 'Turmeric', '1/2 tsp')
        add_ing(kapha_lunch1, 'Ginger', '1 tsp')

        # Dinner
        kapha_dinner1, _ = Recipe.objects.get_or_create(
            name='Red Lentil Soup with Bitter Greens',
            defaults={
                'description': 'Light, warming, and detoxifying dinner',
                'prep_time_minutes': 10, 'cook_time_minutes': 20, 'servings': 2,
                'meal_type': 'dinner', 'cuisine': 'ayurvedic',
                'vata_effect': 'increases', 'pitta_effect': 'increases', 'kapha_effect': 'balances',
                'energy': 'heating', 'digestibility': 'easy',
                'ingredients': "1 cup red lentils\n1 cup mustard greens\n1 tsp ginger\n1/2 tsp cumin",
                'instructions': "1. Boil lentils with ginger and cumin.\n2. Add greens in the last 5 minutes.",
                'calories_per_serving': 280
            }
        )
        kapha_dinner1.tags.set(get_tags(['Kapha Balancing', 'Warming', 'Easy to Digest']))
        add_ing(kapha_dinner1, 'Red Lentils', '1 cup', True)
        add_ing(kapha_dinner1, 'Ginger', '1 tsp')
        add_ing(kapha_dinner1, 'Cumin', '1/2 tsp')

        # Classic Kitchari (Updated)
        kitchari, _ = Recipe.objects.get_or_create(
            name='Classic Kitchari',
            defaults={
                'description': 'A nourishing one-pot meal perfect for all doshas. Known as the ultimate Ayurvedic comfort food',
                'prep_time_minutes': 10, 'cook_time_minutes': 30, 'servings': 4,
                'meal_type': 'lunch', 'cuisine': 'ayurvedic',
                'vata_effect': 'balances', 'pitta_effect': 'balances', 'kapha_effect': 'neutral',
                'energy': 'neutral', 'digestibility': 'easy',
                'is_vegetarian': True, 'is_vegan': True,
                'ingredients': "1 cup basmati rice\n1 cup mung dal (split yellow)\n1 tablespoon ghee\n1 teaspoon cumin seeds\n1 teaspoon turmeric powder\n1 teaspoon coriander powder\n4-6 cups water\nSalt to taste\nFresh coriander for garnish",
                'instructions': "1. Rinse rice and dal separately.\n2. Heat ghee, add cumin.\n3. Add rice, dal, and spices.\n4. Add water and simmer for 25-30 minutes.",
                'ayurvedic_notes': 'Kitchari is considered ideal for detoxification and balancing all three doshas.',
                'calories_per_serving': 320
            }
        )
        kitchari.tags.set(get_tags(['Vata Balancing', 'Pitta Balancing', 'Easy to Digest', 'One Pot']))
        add_ing(kitchari, 'Rice (Basmati)', '1 cup', True)
        add_ing(kitchari, 'Mung Dal', '1 cup', True)
        add_ing(kitchari, 'Ghee', '1 tbsp')
        add_ing(kitchari, 'Cumin', '1 tsp')
        add_ing(kitchari, 'Turmeric', '1 tsp')
        add_ing(kitchari, 'Coriander', '1 tsp')

        self.stdout.write(self.style.SUCCESS('Created sample recipes!'))



    def create_seasonal_guidance(self):
        self.stdout.write('Creating seasonal guidance...')
        
        SeasonalGuidance.objects.get_or_create(
            season='spring',
            defaults={
                'description': 'Spring (Vasant) is characterized by warmth and humidity. Kapha accumulated during winter begins to liquefy, making it a time for detoxification.',
                'dominant_dosha': 'kapha',
                'foods_to_favor': 'Light, warming, and easily digestible foods. Bitter greens, sprouts, legumes, and honey.',
                'foods_to_avoid': 'Heavy, oily, cold, and sweet foods. Excessive dairy and cold drinks.',
                'recommended_tastes': 'Bitter, Pungent, Astringent',
                'tastes_to_reduce': 'Sweet, Sour, Salty',
                'hydration_tips': 'Warm water with honey. Herbal teas like ginger and cinnamon.',
                'recommended_spices': 'Turmeric, ginger, black pepper, cumin, mustard seeds.',
                'common_imbalances': 'Colds, allergies, congestion, lethargy, weak digestion'
            }
        )

        SeasonalGuidance.objects.get_or_create(
            season='summer',
            defaults={
                'description': 'Summer (Grishma) is hot and dry, aggravating Pitta dosha. Focus on cooling, hydrating foods.',
                'dominant_dosha': 'pitta',
                'foods_to_favor': 'Cool fruits (melons, coconut), cucumber, leafy greens, sweet rice, coconut water.',
                'foods_to_avoid': 'Spicy foods, hot drinks, sour fruits, excessive salt, fermented foods.',
                'recommended_tastes': 'Sweet, Bitter, Astringent',
                'tastes_to_reduce': 'Pungent, Sour, Salty',
                'hydration_tips': 'Drink plenty of cool (not ice-cold) water. Coconut water is excellent. Mint and coriander water.',
                'recommended_spices': 'Coriander, fennel, cumin (in moderation), fresh mint, cardamom.',
                'common_imbalances': 'Acidity, skin rashes, anger, inflammation, heat exhaustion'
            }
        )
        
        SeasonalGuidance.objects.get_or_create(
            season='monsoon',
            defaults={
                'description': 'Monsoon (Varsha) brings humidity and variable weather, affecting digestion. Vata can accumulate.',
                'dominant_dosha': 'vata',
                'foods_to_favor': 'Light, warm, freshly cooked foods. Ginger, old grains, warm soups.',
                'foods_to_avoid': 'Raw salads, cold foods, heavy meals, leftovers, street food.',
                'recommended_tastes': 'Pungent, Bitter, Astringent',
                'tastes_to_reduce': 'Sweet, Sour, Salty',
                'hydration_tips': 'Boiled and cooled water. Ginger tea. Avoid rainwater collection.',
                'recommended_spices': 'Ginger, black pepper, turmeric, garlic, asafoetida (hing).',
                'common_imbalances': 'Weak digestion, bloating, common cold, joint pain, water retention'
            }
        )

        SeasonalGuidance.objects.get_or_create(
            season='autumn',
            defaults={
                'description': 'Autumn (Sharad) is a period of transition where the heat of summer clears and Pitta may still be high.',
                'dominant_dosha': 'pitta',
                'foods_to_favor': 'Cooling yet grounding foods. Sweet fruits, ghee, rice, and bitter vegetables.',
                'foods_to_avoid': 'Very hot, spicy, and fermented foods. Excessive sunlight.',
                'recommended_tastes': 'Sweet, Bitter, Astringent',
                'tastes_to_reduce': 'Pungent, Sour, Salty',
                'hydration_tips': 'Room temperature water. Rose-infused water or hibiscus tea.',
                'recommended_spices': 'Coriander, fennel, cardamom, turmeric.',
                'common_imbalances': 'Skin issues, acidity, irritability, liver issues'
            }
        )

        SeasonalGuidance.objects.get_or_create(
            season='early_winter',
            defaults={
                'description': 'Early Winter (Hemant) is cold and pleasant. Digestive fire (Agni) is strongest, allowing for heavier meals.',
                'dominant_dosha': 'vata',
                'foods_to_favor': 'Nourishing, warm, and oily foods. Whole grains, nuts, dairy, and warming spices.',
                'foods_to_avoid': 'Cold, light, and dry foods. Raw vegetables and cold drinks.',
                'recommended_tastes': 'Sweet, Sour, Salty',
                'tastes_to_reduce': 'Pungent, Bitter, Astringent',
                'hydration_tips': 'Warm water, warm milk with spices, herbal chais.',
                'recommended_spices': 'Cinnamon, ginger, cloves, nutmeg, black pepper.',
                'common_imbalances': 'Dry skin, constipation, anxiety, disturbed sleep'
            }
        )

        SeasonalGuidance.objects.get_or_create(
            season='late_winter',
            defaults={
                'description': 'Late Winter (Shishir) is the coldest period. Kapha begins to accumulate as the weather remains cold and damp.',
                'dominant_dosha': 'kapha',
                'foods_to_favor': 'Warm, spicy, and light foods. Stimulating spices and slightly less oily foods than early winter.',
                'foods_to_avoid': 'Cold and frozen foods. Excessive sweets and heavy dairy.',
                'recommended_tastes': 'Pungent, Bitter, Astringent',
                'tastes_to_reduce': 'Sweet, Sour, Salty',
                'hydration_tips': 'Hot water with ginger. Stimulating herbal teas.',
                'recommended_spices': 'Black pepper, dried ginger, pippali, turmeric.',
                'common_imbalances': 'Congestion, heaviness, slow metabolism, depression'
            }
        )
        
        self.stdout.write(self.style.SUCCESS('Created seasonal guidance!'))


    def create_daily_routines(self):
        self.stdout.write('Creating daily routines...')
        
        DailyRoutine.objects.get_or_create(
            dosha='vata',
            defaults={
                'wake_time_recommendation': '6:00-7:00 AM',
                'morning_rituals': 'Warm oil self-massage (abhyanga), warm shower, gentle yoga or stretching',
                'morning_exercise': 'Gentle yoga, walking, tai chi. Avoid intense cardio',
                'breakfast_time': '7:30-8:00 AM',
                'breakfast_description': 'Never skip! Warm oatmeal, warm milk with spices, cooked fruits',
                'lunch_time': '12:00-1:00 PM',
                'lunch_description': 'Largest meal: rice, dal, cooked vegetables with ghee. Warm and grounding',
                'dinner_time': '6:00-6:30 PM',
                'dinner_description': 'Warm soup, kitchari, or light cooked meal. Avoid raw foods',
                'water_drinking_times': 'Sip warm water throughout the day. Avoid ice cold drinks',
                'snack_timing': 'If needed: warm milk at 4 PM, soaked almonds',
                'evening_activities': 'Calming activities, gentle music, warm bath, meditation',
                'sleep_time_recommendation': '10:00-10:30 PM',
                'eating_pace_tips': 'Eat slowly in a calm environment. Chew thoroughly. Eat at regular times',
                'food_combinations_to_avoid': 'Avoid mixing milk with sour fruits, fish with dairy, hot and cold foods together',
                'special_tips': 'Maintain routine! Vata thrives on regularity. Stay warm, avoid excessive travel'
            }
        )
        
        DailyRoutine.objects.get_or_create(
            dosha='pitta',
            defaults={
                'wake_time_recommendation': '5:30-6:00 AM',
                'morning_rituals': 'Cool shower, meditation to calm the mind, pranayama (cooling breath)',
                'morning_exercise': 'Moderate intensity: swimming, cycling, yoga. Avoid competitive sports',
                'breakfast_time': '7:00-7:30 AM',
                'breakfast_description': 'Cool or room temperature: fresh fruits, coconut, sweet grains',
                'lunch_time': '12:00 PM',
                'lunch_description': 'Moderate meal with cooling foods, salads okay. Avoid excessive spices',
                'dinner_time': '6:30-7:00 PM',
                'dinner_description': 'Light meal, can include raw salads. Room temperature or cool',
                'water_drinking_times': 'Cool water or coconut water throughout the day',
                'snack_timing': 'Fresh fruits, coconut water, dates',
                'evening_activities': 'Moonlight walks, cooling activities, creative pursuits',
                'sleep_time_recommendation': '10:00 PM',
                'eating_pace_tips': 'Eat mindfully without rush. Let go of perfectionism about food',
                'food_combinations_to_avoid': 'Avoid hot spices with sour foods, yogurt at night, fried-spicy combinations',
                'special_tips': 'Keep cool! Avoid midday sun. Practice patience and gentleness. Cooling foods are key'
            }
        )
        
        DailyRoutine.objects.get_or_create(
            dosha='kapha',
            defaults={
                'wake_time_recommendation': 'Before 6:00 AM (earlier is better)',
                'morning_rituals': 'Dry brushing, vigorous self-massage, hot shower, stimulating breathwork',
                'morning_exercise': 'Vigorous exercise: running, aerobics, dynamic yoga. Sweat is good!',
                'breakfast_time': '7:00-8:00 AM (or skip if not hungry)',
                'breakfast_description': 'Light: warm spiced tea, fresh fruits, or skip breakfast',
                'lunch_time': '11:30 AM-12:00 PM',
                'lunch_description': 'Main meal with warming spices, light grains, lots of vegetables',
                'dinner_time': '5:30-6:00 PM',
                'dinner_description': 'Very light and early: soup or steamed vegetables only',
                'water_drinking_times': 'Warm water or ginger tea. Drink sparingly with meals',
                'snack_timing': 'Avoid snacking. Eat only when truly hungry',
                'evening_activities': 'Active pursuits, social engagement, avoid sedentary habits',
                'sleep_time_recommendation': '10:00-10:30 PM (avoid oversleeping)',
                'eating_pace_tips': 'Eat only when hungry, not out of boredom. Stay active after meals',
                'food_combinations_to_avoid': 'Avoid dairy with meals, cold drinks with food, excessive sweets',
                'special_tips': 'Stay active! Favor light, dry, warming foods. Use plenty of spices. Avoid day sleep'
            }
        )
        
        self.stdout.write(self.style.SUCCESS('Created daily routines!'))

    def create_pantry_staples(self):
        self.stdout.write('Creating pantry staples...')
        
        staples_data = [
            # Vata
            ('vata', 'Basmati Rice', 'grains', 1, 'Easy to digest and grounding for Vata', 'Use as a base for most meals'),
            ('vata', 'Ghee', 'oils', 1, 'Most nourishing for Vata', 'Use liberally in cooking and on food'),
            ('vata', 'Sesame Oil', 'oils', 1, 'Warming and grounding', 'For cooking and self-massage'),
            ('vata', 'Cumin Seeds', 'spices', 1, 'Aids digestion', 'Use in tempering dal and vegetables'),
            ('vata', 'Ginger (fresh)', 'spices', 1, 'Warming and digestive', 'Use daily in food and tea'),
            ('vata', 'Cardamom', 'spices', 2, 'Calming and aromatic', 'Add to warm milk or chai'),
            ('vata', 'Almonds', 'nuts_seeds', 2, 'Nourishing (use soaked)', 'Soak overnight, peel, eat in morning'),
            
            # Pitta
            ('pitta', 'Basmati Rice', 'grains', 1, 'Cooling and satisfying', 'Main grain for Pitta'),
            ('pitta', 'Ghee (in moderation)', 'oils', 2, 'Cooling despite being an oil', 'Use moderately'),
            ('pitta', 'Coconut Oil', 'oils', 1, 'Very cooling', 'For cooking and cooling'),
            ('pitta', 'Coriander', 'spices', 1, 'Cooling spice', 'Use liberally'),
            ('pitta', 'Cumin', 'spices', 1, 'Cooling digestive aid', 'Safe spice for Pitta'),
            ('pitta', 'Fennel Seeds', 'spices', 1, 'Cooling and sweet', 'Chew after meals or make tea'),
            ('pitta', 'Coconut (fresh or dried)', 'other', 2, 'Very cooling', 'Add to dishes or smoothies'),
            
            # Kapha
            ('kapha', 'Quinoa', 'grains', 1, 'Light and protein-rich', 'Better than heavy rice'),
            ('kapha', 'Barley', 'grains', 2, 'Drying and light', 'Excellent for Kapha'),
            ('kapha', 'Honey (raw, unheated)', 'sweeteners', 1, 'Scrapes ama (toxins)', 'Never heat it, use raw'),
            ('kapha', 'Black Pepper', 'spices', 1, 'Stimulating and warming', 'Use generously'),
            ('kapha', 'Ginger (dry)', 'spices', 1, 'Highly warming', 'Make ginger tea daily'),
            ('kapha', 'Turmeric', 'spices', 1, 'Cleansing', 'Use in cooking daily'),
            ('kapha', 'Cinnamon', 'spices', 2, 'Warming and metabolic', 'Add to tea or breakfast'),
        ]
        
        for dosha, item, category, priority, desc, usage in staples_data:
            PantryStaple.objects.get_or_create(
                dosha=dosha,
                item_name=item,
                defaults={
                    'category': category,
                    'priority': priority,
                    'description': desc,
                    'usage_tips': usage
                }
            )
        
        self.stdout.write(self.style.SUCCESS('Created pantry staples!'))
