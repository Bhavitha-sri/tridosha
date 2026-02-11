from django.urls import path
from . import views

app_name = 'dosha_assessment'

urlpatterns = [
    path('', views.quiz_intro, name='quiz_intro'),
    path('start/', views.start_quiz, name='start_quiz'),
    path('<int:assessment_id>/question/<int:question_number>/', views.quiz_question, name='quiz_question'),
    path('<int:assessment_id>/results/', views.quiz_results, name='quiz_results'),
    path('my-assessments/', views.my_assessments, name='my_assessments'),
]
