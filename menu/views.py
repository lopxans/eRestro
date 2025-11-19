from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from datetime import timedelta

from .models import MenuItem
from .forms import MenuForm



# Menu List + Search View
def menu(request):
    """Display all non-deleted menu items. (Yo normal user menu list ko lagi)"""

    searched = request.GET.get('searched', '')

    menus = MenuItem.objects.filter(is_deleted=False)

    if searched:
        menus = menus.filter(
            Q(name__icontains=searched) |
            Q(description__icontains=searched)
        )

    return render(request, 'menu/menu.html', {
        'menus': menus,
        'searched': searched
    })



# Single Menu Detail Page
def menu_detail(request, pk):
    """Display a single menu item detail."""
    menu = get_object_or_404(MenuItem, pk=pk, is_deleted=False)
    return render(request, 'menu/menu_detail.html', {'menu': menu})



# Create Menu
def menu_create(request):
    """Create a new menu item."""

    if request.method == 'POST':
        form = MenuForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Menu item created successfully!")
            return redirect('menu')
    else:
        form = MenuForm()

    return render(request, 'menu/menu_form.html', {'form': form})


# Update Menu
def menu_update(request, pk):
    """Update an existing menu item."""

    menu = get_object_or_404(MenuItem, pk=pk, is_deleted=False)

    if request.method == 'POST':
        form = MenuForm(request.POST, request.FILES, instance=menu)
        if form.is_valid():
            form.save()
            messages.success(request, "Menu item updated successfully!")
            return redirect('menu')
    else:
        form = MenuForm(instance=menu)

    return render(request, 'menu/menu_form.html', {'form': form})


# Soft Delete (Move to Recycle Bin)
def menu_soft_delete(request, pk):
    """Soft delete (Recycle bin ma pathaune)"""

    menu = get_object_or_404(MenuItem, pk=pk, is_deleted=False)
    menu.soft_delete()
    messages.warning(request, "Menu item moved to recycle bin!")
    return redirect('menu')


# Recycle Bin
def recycle(request):
    """
    Show all soft-deleted items. 
    Automatically hard-delete if deleted 30 days ago.
    """

    thirty_days_ago = timezone.now() - timedelta(days=30)

    # Clean up: 30 days exceed bhako item hard delete
    MenuItem.objects.filter(
        is_deleted=True,
        deleted_at__lte=thirty_days_ago
    ).delete()

    deleted_menus = MenuItem.objects.filter(is_deleted=True)

    return render(request, 'menu/recycle.html', {
        'deleted_menus': deleted_menus
    })


# Restore Menu Item
def menu_restore(request, pk):
    """Recycle bin bata restore garne."""
    menu = get_object_or_404(MenuItem, pk=pk, is_deleted=True)
    menu.restore()
    messages.success(request, "Menu item restored successfully!")
    return redirect('recycle')


# Hard Delete
def menu_hard_delete(request, pk):
    """Permanent delete (Recycle bin bata purai delete)."""

    menu = get_object_or_404(MenuItem, pk=pk)
    menu.delete()
    messages.error(request, "Menu item deleted permanently!")
    return redirect('recycle')

def clear_all(request):
    """Purai recycle bin clear garne (hard delete all)."""
    MenuItem.objects.filter(is_deleted=True).delete()
    messages.error(request, "Recycle bin cleared permanently!")
    return redirect('recycle')


# Restore All
def menu_all_restore(request):
    """Recycle bin ma bhako sabai restore garne."""

    MenuItem.objects.filter(is_deleted=True).update(is_deleted=False, deleted_at=None)
    messages.success(request, "All menu items restored!")
    return redirect('recycle')
