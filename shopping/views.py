from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST, require_http_methods
from django.http import JsonResponse, HttpResponse
from django.contrib import messages
from .models import ShoppingList, ShoppingListItem, PantryStaple
from .utils import generate_shopping_list, get_pantry_staples
from meal_plans.models import MealPlan
import csv
from django.utils import timezone


@login_required
def shopping_dashboard(request):
    """View all shopping lists"""
    # Active lists (not completed)
    active_lists = ShoppingList.objects.filter(
        user=request.user, 
        is_completed=False
    ).order_by('-created_at')
    
    # Completed lists
    completed_lists = ShoppingList.objects.filter(
        user=request.user, 
        is_completed=True
    ).order_by('-created_at')[:5]
    
    # Available meal plans (to generate from)
    meal_plans = MealPlan.objects.filter(user=request.user).order_by('-start_date')[:5]
    
    context = {
        'active_lists': active_lists,
        'completed_lists': completed_lists,
        'meal_plans': meal_plans
    }
    return render(request, 'shopping/dashboard.html', context)

@login_required
def create_list_from_plan(request, meal_plan_id):
    """Generate a new list from a meal plan"""
    shopping_list = generate_shopping_list(request.user, meal_plan_id)
    return redirect('shopping:list_detail', list_id=shopping_list.id)

@login_required
def list_detail(request, list_id):
    """View and manage a specific shopping list"""
    shopping_list = get_object_or_404(ShoppingList, id=list_id, user=request.user)
    
    # Group items by category
    items = shopping_list.items.all().order_by('is_checked', 'item_name')
    grouped_items = {}
    
    for item in items:
        cat_display = item.get_category_display()
        if cat_display not in grouped_items:
            grouped_items[cat_display] = []
        grouped_items[cat_display].append(item)
        
    # Get cleanup suggestions (staples)
    staples = get_pantry_staples(request.user)
        
    context = {
        'shopping_list': shopping_list,
        'grouped_items': grouped_items,
        'staples': staples
    }
    return render(request, 'shopping/list_detail.html', context)

@login_required
@require_POST
def toggle_item(request, item_id):
    """Toggle item checked status (AJAX friendly)"""
    item = get_object_or_404(ShoppingListItem, id=item_id, shopping_list__user=request.user)
    item.is_checked = not item.is_checked
    item.save()
    
    # Return JSON for AJAX requests
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'status': 'success',
            'is_checked': item.is_checked,
            'item_id': item.id
        })
    
    # Fallback for non-AJAX requests
    return redirect('shopping:list_detail', list_id=item.shopping_list.id)

@login_required
@require_POST
def add_custom_item(request, list_id):
    """Add a manual item to the list"""
    shopping_list = get_object_or_404(ShoppingList, id=list_id, user=request.user)
    name = request.POST.get('item_name')
    qty = request.POST.get('quantity', '1')
    
    if name:
        ShoppingListItem.objects.create(
            shopping_list=shopping_list,
            item_name=name,
            quantity=qty,
            category='other'
        )
    return redirect('shopping:list_detail', list_id=shopping_list.id)

@login_required
@require_POST
def complete_list(request, list_id):
    """Mark a shopping list as completed/archived"""
    shopping_list = get_object_or_404(ShoppingList, id=list_id, user=request.user)
    shopping_list.is_completed = True
    shopping_list.save()
    messages.success(request, f"List '{shopping_list.name}' has been archived.")
    return redirect('shopping:dashboard')

@login_required
@require_POST
def delete_list(request, list_id):
    """Permanently delete a shopping list"""
    shopping_list = get_object_or_404(ShoppingList, id=list_id, user=request.user)
    name = shopping_list.name
    shopping_list.delete()
    messages.warning(request, f"List '{name}' has been deleted.")
    return redirect('shopping:dashboard')


@login_required
@require_http_methods(["POST"])
def rename_list(request, list_id):
    """Rename a shopping list"""
    shopping_list = get_object_or_404(ShoppingList, id=list_id, user=request.user)
    new_name = request.POST.get('new_name', '').strip()
    
    if new_name:
        old_name = shopping_list.name
        shopping_list.name = new_name
        shopping_list.save()
        messages.success(request, f"List renamed from '{old_name}' to '{new_name}'.")
    else:
        messages.error(request, "List name cannot be empty.")
    
    return redirect('shopping:list_detail', list_id=shopping_list.id)


@login_required
@require_POST
def quick_add_staple(request, list_id):
    """Quickly add a pantry staple to the shopping list"""
    shopping_list = get_object_or_404(ShoppingList, id=list_id, user=request.user)
    staple_id = request.POST.get('staple_id')
    
    try:
        staple = PantryStaple.objects.get(id=staple_id)
        
        # Check if item already exists in the list
        existing = ShoppingListItem.objects.filter(
            shopping_list=shopping_list,
            item_name__iexact=staple.item_name
        ).first()
        
        if existing:
            messages.info(request, f"'{staple.item_name}' is already on your list.")
        else:
            ShoppingListItem.objects.create(
                shopping_list=shopping_list,
                item_name=staple.item_name,
                quantity='1',
                category=staple.category,
                notes=staple.description[:100] if staple.description else ''
            )
            messages.success(request, f"Added '{staple.item_name}' to your list.")
    except PantryStaple.DoesNotExist:
        messages.error(request, "Staple not found.")
    
    return redirect('shopping:list_detail', list_id=shopping_list.id)


@login_required
def export_list(request, list_id):
    """Export shopping list to CSV"""
    shopping_list = get_object_or_404(ShoppingList, id=list_id, user=request.user)
    items = shopping_list.items.all().order_by('category', 'item_name')
    
    # Create CSV response
    response = HttpResponse(content_type='text/csv')
    filename = f"shopping_list_{shopping_list.name.replace(' ', '_')}_{timezone.localtime(timezone.now()).strftime('%Y%m%d')}.csv"
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    
    writer = csv.writer(response)
    
    # Header
    writer.writerow(['Shopping List', shopping_list.name])
    writer.writerow(['Created', shopping_list.created_at.strftime('%Y-%m-%d %H:%M')])
    writer.writerow([])
    
    # Column headers
    writer.writerow(['Item Name', 'Quantity', 'Category', 'Notes', 'Checked'])
    
    # Items
    for item in items:
        writer.writerow([
            item.item_name,
            item.quantity,
            item.get_category_display(),
            item.notes,
            '✓' if item.is_checked else ''
        ])
    
    return response


