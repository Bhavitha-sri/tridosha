# Tridosha - Ayurvedic Diet Recommendation Website

A comprehensive Django-based web application that provides personalized Ayurvedic diet recommendations based on users' dosha profiles (Vata, Pitta, Kapha).

## 🌿 Features

### Current Features
- ✅ Django 5.2.11 project structure with 9 modular apps
- ✅ Responsive Bootstrap 5 UI with custom Ayurvedic theme
- ✅ Medical disclaimer integration
- ✅ Base template and homepage

### Planned Features
1. **Dosha Assessment** - Interactive quiz to determine your body-mind constitution
2. **Personalized Diet Recommendations** - Foods to favor, limit, and avoid
3. **Recipe Library** - Dosha-tagged recipes with seasonal filters
4. **Meal Plan Generator** - Automated weekly/daily meal planning
5. **Progress Tracking** - Monitor symptoms and wellness metrics
6. **Shopping Lists** - Auto-generated grocery lists from meal plans
7. **Seasonal Guidance** - Ritucharya and Dinacharya recommendations
8. **User Accounts** - Secure authentication and data privacy

## 🏗️ Project Structure

```
tridosha/
├── manage.py
├── tridosha/              # Main project settings
├── accounts/              # User authentication & profiles
├── dosha_assessment/      # Quiz and dosha calculation
├── user_profiles/         # Personal info & preferences
├── diet_recommendations/  # Recommendation engine
├── recipes/               # Recipe library
├── meal_plans/            # Meal plan generator
├── progress_tracking/     # Symptom tracking
├── seasonal_guidance/     # Ritucharya/Dinacharya
├── shopping/              # Shopping lists
├── templates/             # HTML templates
└── static/                # CSS, JS, images
```

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- pip

### Installation

1. **Install dependencies:**
```bash
pip install django pillow django-crispy-forms crispy-bootstrap5
```

2. **Run migrations:**
```bash
python manage.py migrate
```

3. **Create a superuser (for admin access):**
```bash
python manage.py createsuperuser
```

4. **Run the development server:**
```bash
python manage.py runserver
```

5. **Access the application:**
   - Homepage: http://localhost:8000/
   - Admin panel: http://localhost:8000/admin/

## 📦 Installed Packages

- **Django 5.2.11** - Web framework
- **Pillow** - Image processing
- **django-crispy-forms** - Form styling
- **crispy-bootstrap5** - Bootstrap 5 templates for forms

## ⚙️ Configuration

- **Database:** SQLite (default, configured for development)
- **Timezone:** Asia/Kolkata
- **Templates:** Located in `/templates` directory
- **Static Files:** Located in `/static` directory
- **Media Files:** Located in `/media` directory

## 🎨 Design

The UI features:
- Modern, vibrant color palette with dosha-themed gradients
- Responsive Bootstrap 5 layout
- Smooth animations and hover effects
- Custom CSS with Ayurvedic aesthetic
- Medical disclaimers prominently displayed

## 📝 Next Steps

See `implementation_plan.md` in the project artifacts for detailed development roadmap.

Recommended MVP approach:
1. Build dosha assessment quiz
2. Create user authentication
3. Implement basic diet recommendations
4. Add recipe library
5. Develop meal plan generator

## ⚠️ Important Notice

This application provides educational content based on Ayurvedic principles and is **not a substitute for professional medical advice**. Users should always consult qualified healthcare practitioners before making significant dietary changes.

## 📄 License

Copyright © 2026 Tridosha. All rights reserved.

## 🤝 Contributing

This is a personal project. If you'd like to contribute or have suggestions, please contact the project maintainer.

---

**Built with Django for balanced health and wellness through Ayurveda** 🌿
