from django.urls import path
from .views import *

urlpatterns = [
    # Main menu pages
    path('', menu, name='menu'),
    path('<int:pk>/', menu_detail, name='menu_detail'),

    # CRUD
    path('create/', menu_create, name='menu_create'),
    path('<int:pk>/update/', menu_update, name='menu_update'),
    path('<int:pk>/delete/', menu_soft_delete, name='menu_soft_delete'),  # Soft delete → recycle bin

    # Recycle Bin & Restore
    path('recycle/', recycle, name='recycle'),                  # Recycle bin listing
    path('<int:pk>/restore/', menu_restore, name='menu_restore'),  # Restore single
    path('restore-all/', menu_all_restore, name='menu_all_restore'), # Restore all
    path('<int:pk>/hard-delete/', menu_hard_delete, name='menu_hard_delete'),  # Permanent delete
    path('clear-all/', clear_all, name='clear_all'),  # clear_all
]
