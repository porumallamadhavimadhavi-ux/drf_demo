from django.urls import path
from .views import student_view,update_student,delete_by_id,view_all_student,view_by_id

urlpatterns = [
    path('operations', student_view),
    path('update/<int:id>', update_student),
    path('delete/<int:id>',delete_by_id),
    path('view_all/',view_all_student),
    path('view_by_id/<int:id>',view_by_id),
]