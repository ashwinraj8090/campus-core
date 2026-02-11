from django.urls import path
from . import views

urlpatterns = [
    path("catalog/", views.course_catalog, name="course_catalog"),
    path("add/", views.course_add, name="course_add"),
    path("delete/<int:id>/", views.course_delete, name="course_delete"),
    path("update/<int:id>/", views.course_update, name="course_update"),
]
