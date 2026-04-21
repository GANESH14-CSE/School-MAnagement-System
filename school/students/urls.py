from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('students/', views.students_list, name='students_list'),
    path('student/<int:id>/', views.student_dashboard, name='student_dashboard'),
    path('dashboard/', views.dashboard),
    path('fees/', views.fees_view),
    path('pdf/<int:id>/', views.generate_pdf, name='generate_pdf'),
    path('pay/<int:id>/', views.payment_page, name='payment'),
]