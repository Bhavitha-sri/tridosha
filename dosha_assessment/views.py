from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import QuestionCategory, Question, Assessment, Answer, DoshaResult


def quiz_intro(request):
    """Introduction page for the dosha quiz"""
    return render(request, 'dosha_assessment/quiz_intro.html')


def start_quiz(request):
    """Start a new assessment"""
    # Create new assessment
    if request.user.is_authenticated:
        assessment = Assessment.objects.create(user=request.user)
    else:
        # For anonymous users, ensure session exists
        if not request.session.session_key:
            request.session.create()
        assessment = Assessment.objects.create(session_key=request.session.session_key)
    
    return redirect('dosha_assessment:quiz_question', assessment_id=assessment.id, question_number=1)


def quiz_question(request, assessment_id, question_number):
    """Display quiz question and handle answer submission"""
    assessment = get_object_or_404(Assessment, id=assessment_id, is_completed=False)
    questions = Question.objects.filter(is_active=True).order_by('category__order', 'order')
    
    if question_number > questions.count():
        return redirect('dosha_assessment:quiz_results', assessment_id=assessment.id)
    
    current_question = questions[question_number - 1]
    total_questions = questions.count()
    progress_percentage = int((question_number / total_questions) * 100)
    
    if request.method == 'POST':
        selected_option_id = request.POST.get('selected_option')
        if selected_option_id:
            option = current_question.options.get(id=selected_option_id)
            
            # Calculate weighted score based on option tendencies
            vata_score = option.vata_tendency * current_question.vata_weight
            pitta_score = option.pitta_tendency * current_question.pitta_weight
            kapha_score = option.kapha_tendency * current_question.kapha_weight
            
            # Save or update answer
            Answer.objects.update_or_create(
                assessment=assessment,
                question=current_question,
                defaults={'selected_option': selected_option_id}
            )
            
            # Move to next question
            if question_number < total_questions:
                return redirect('dosha_assessment:quiz_question', 
                              assessment_id=assessment.id, 
                              question_number=question_number + 1)
            else:
                # Quiz complete, calculate results
                assessment.calculate_results()
                return redirect('dosha_assessment:quiz_results', assessment_id=assessment.id)
    
    # Get previous answer if exists
    previous_answer = Answer.objects.filter(
        assessment=assessment,
        question=current_question
    ).first()
    
    context = {
        'assessment': assessment,
        'question': current_question,
        'question_number': question_number,
        'total_questions': total_questions,
        'progress_percentage': progress_percentage,
        'previous_answer': previous_answer,
        'can_go_back': question_number > 1,
    }
    
    return render(request, 'dosha_assessment/quiz_question.html', context)


def quiz_results(request, assessment_id):
    """Display quiz results with dosha breakdown"""
    assessment = get_object_or_404(Assessment, id=assessment_id)
    
    # Ensure results are calculated
    if not assessment.is_completed:
        assessment.calculate_results()
    
    # Get dosha information
    doshas = [
        {
            'name': 'Vata',
            'score': assessment.vata_score,
            'emoji': '💨',
            'color': 'purple',
            'description': 'Air & Space - Movement, creativity, flexibility',
            'characteristics': [
                'Quick thinking and creative',
                'Light and energetic',
                'Changeable and adaptable',
                'Prone to anxiety when imbalanced'
            ]
        },
        {
            'name': 'Pitta',
            'score': assessment.pitta_score,
            'emoji': '🔥',
            'color': 'orange',
            'description': 'Fire & Water - Transformation, intelligence, ambition',
            'characteristics': [
                'Sharp intellect and focused',
                'Strong digestion and appetite',
                'Goal-oriented and competitive',
                'Prone to anger when imbalanced'
            ]
        },
        {
            'name': 'Kapha',
            'score': assessment.kapha_score,
            'emoji': '🌊',
            'color': 'blue',
            'description': 'Earth & Water - Stability, strength, endurance',
            'characteristics': [
                'Calm and steady temperament',
                'Strong and stable build',
                'Compassionate and nurturing',
                'Prone to lethargy when imbalanced'
            ]
        }
    ]
    
    # Sort by score for display
    doshas_sorted = sorted(doshas, key=lambda x: x['score'], reverse=True)
    primary_dosha = doshas_sorted[0]
    secondary_dosha = doshas_sorted[1] if doshas_sorted[1]['score'] > 25 else None
    
    context = {
        'assessment': assessment,
        'doshas': doshas,
        'primary_dosha': primary_dosha,
        'secondary_dosha': secondary_dosha,
    }
    
    return render(request, 'dosha_assessment/quiz_results.html', context)


@login_required
def my_assessments(request):
    """List user's past assessments"""
    assessments = Assessment.objects.filter(
        user=request.user,
        is_completed=True
    ).order_by('-created_at')
    
    context = {
        'assessments': assessments
    }
    
    return render(request, 'dosha_assessment/my_assessments.html', context)
