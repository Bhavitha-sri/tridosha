from django.core.management.base import BaseCommand
from shopping.models import PantryStaple


class Command(BaseCommand):
    help = 'Populate pantry staples for each dosha'

    def handle(self, *args, **options):
        # Clear existing data
        PantryStaple.objects.all().delete()

        # Vata Staples
        vata_staples = [
            ('Rice', 'grains', 'Grounding and nourishing for Vata dosha', 1,
             'Use in daily meals. Basmati rice is especially recommended.'),
            ('Sesame Oil', 'oils', 'Warming and grounding oil for Vata', 1,
             'Use for cooking and oil massage (abhyanga).'),
            ('Ghee', 'oils', 'Most balancing fat for Vata constitution', 1,
             'Use liberally in cooking and food preparation.'),
            ('Mung Beans', 'legumes', 'Easy to digest protein for Vata', 1,
             'Cook well and serve with spices. Ideal for kitchari.'),
            ('Ginger', 'spices', 'Stimulates digestion for Vata types', 2,
             'Use fresh ginger in cooking and tea.'),
            ('Cumin', 'spices', 'Enhances digestion without aggravating Vata', 2,
             'Add to curries and dal dishes.'),
            ('Turmeric', 'spices', 'Anti-inflammatory, warming for Vata', 2,
             'Use in daily cooking and golden milk.'),
            ('Milks & Yogurt', 'dairy', 'Nourishing and building for Vata', 1,
             'Take warm with ghee and spices.'),
            ('Almonds', 'nuts_seeds', 'Nutritive and grounding for Vata', 2,
             'Soak overnight, peel and eat, or use in milk.'),
            ('Dates', 'sweeteners', 'Sweet and building for Vata', 2,
             'Use as natural sweetener in warm milk.'),
            ('Warm Herbal Teas', 'beverages', 'Soothing and stabilizing', 2,
             'Ginger, tulsi, and chamomile teas are excellent.'),
        ]

        for name, category, description, priority, usage in vata_staples:
            PantryStaple.objects.create(
                dosha='vata',
                item_name=name,
                category=category,
                description=description,
                priority=priority,
                usage_tips=usage
            )

        # Pitta Staples
        pitta_staples = [
            ('Coconut Oil', 'oils', 'Cooling and soothing for Pitta', 1,
             'Best oil for Pitta. Use for cooking and oil massage.'),
            ('Ghee', 'oils', 'Cooling ghee supports Pitta health', 1,
             'Less than Vata but still beneficial when used mindfully.'),
            ('Barley', 'grains', 'Cooling grain for Pitta constitution', 2,
             'Use in place of rice sometimes for variety.'),
            ('Basmati Rice', 'grains', 'Cooling and easy to digest for Pitta', 1,
             'Best rice choice for Pitta type individuals.'),
            ('Mung Beans', 'legumes', 'Cooling and light protein for Pitta', 1,
             'Perfect for Pitta digestion. Cook with cooling spices.'),
            ('Cilantro', 'spices', 'Cooling herb that aids Pitta digestion', 2,
             'Add fresh to salads, curries, and chutneys.'),
            ('Fennel Seeds', 'spices', 'Cooling and soothing for Pitta', 2,
             'Chew after meals or brew as tea.'),
            ('Cardamom', 'spices', 'Cooling aromatic for Pitta', 2,
             'Add to tea, desserts, and rice dishes.'),
            ('Coconut', 'nuts_seeds', 'Very cooling, nourishing for Pitta', 1,
             'Fresh coconut, coconut water, and shredded coconut.'),
            ('Milk & Lassi', 'dairy', 'Cooling dairy for Pitta', 1,
             'Take cool but not iced. Yogurt lassi is ideal.'),
            ('Pomegranate', 'fruits', 'Cooling and cleansing for Pitta', 2,
             'Pomegranate juice is excellent for Pitta.'),
            ('Cooling Herbal Teas', 'beverages', 'Soothing for heated Pitta', 2,
             'Hibiscus, mint, and rose petal teas are cooling.'),
        ]

        for name, category, description, priority, usage in pitta_staples:
            PantryStaple.objects.create(
                dosha='pitta',
                item_name=name,
                category=category,
                description=description,
                priority=priority,
                usage_tips=usage
            )

        # Kapha Staples
        kapha_staples = [
            ('Mustard Oil', 'oils', 'Stimulating and warming for Kapha', 1,
             'Use for cooking and dry massage (garshana).'),
            ('Sesame Oil', 'oils', 'Warming and stimulating for Kapha', 2,
             'Use for self-massage to stimulate circulation.'),
            ('Millet', 'grains', 'Light and drying for Kapha', 1,
             'Best grain choice for Kapha constitution.'),
            ('Quinoa', 'grains', 'Light protein grain for Kapha', 2,
             'Easy to prepare and energizing.'),
            ('Chickpeas', 'legumes', 'Stimulating and light for Kapha', 1,
             'Cook well-spiced to aid digestion.'),
            ('Black Beans', 'legumes', 'Drying and light for Kapha', 2,
             'Excellent for grounding Kapha energy.'),
            ('Chili Peppers', 'spices', 'Stimulating and warming for Kapha', 2,
             'Add heat to meals to boost metabolism.'),
            ('Black Pepper', 'spices', 'Stimulating and warming for Kapha', 1,
             'Add to every meal to enhance digestion.'),
            ('Ginger', 'spices', 'Warming and stimulating for Kapha', 1,
             'Fresh ginger is essential for Kapha.'),
            ('Dry Herbs', 'spices', 'Stimulating and warming properties', 2,
             'Oregano, thyme, and other dry herbs support Kapha.'),
            ('Seeds', 'nuts_seeds', 'Light and stimulating for Kapha', 2,
             'Sunflower and pumpkin seeds are ideal.'),
            ('Warm Spiced Teas', 'beverages', 'Stimulating for sluggish Kapha', 2,
             'Ginger, cardamom, and cinnamon teas.'),
        ]

        for name, category, description, priority, usage in kapha_staples:
            PantryStaple.objects.create(
                dosha='kapha',
                item_name=name,
                category=category,
                description=description,
                priority=priority,
                usage_tips=usage
            )

        # General Staples (for all doshas)
        general_staples = [
            ('Turmeric', 'spices', 'Universal healing spice with anti-inflammatory properties', 1,
             'Used in Ayurveda for centuries. Add to daily meals and golden milk.'),
            ('Rock Salt', 'spices', 'Better than table salt, used in Ayurvedic cooking', 1,
             'Use instead of refined table salt in all dishes.'),
            ('Flax Seeds', 'nuts_seeds', 'Healthy omega-3 fats for all doshas', 2,
             'Soak overnight or grind fresh. Add to smoothies.'),
            ('Honey', 'sweeteners', 'Beneficial for all, especially Kapha when used raw', 2,
             'Add to tea after it cools. Never heat honey.'),
            ('Filtered Water', 'beverages', 'Foundation of Ayurvedic hydration', 1,
             'Boil water and let it cool for optimal health.'),
        ]

        for name, category, description, priority, usage in general_staples:
            PantryStaple.objects.create(
                dosha='general',
                item_name=name,
                category=category,
                description=description,
                priority=priority,
                usage_tips=usage
            )

        self.stdout.write(self.style.SUCCESS('Successfully populated pantry staples'))
