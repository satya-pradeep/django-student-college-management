"""
URL configuration for myproject2 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
1. Add an import:  from my_app import views
2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
1. Add an import:  from other_app.views import Home
2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
1. Import the include() function: from django.urls import include, path
2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from colleges import views

router = DefaultRouter()
router.register(r'colleges', views.CollegeViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # HTML Template Views
    path('', views.home, name='home'),
    path('edit/<int:id>/', views.edit_college, name='edit_college'),
    path('delete/<int:id>/', views.delete_college, name='delete_college'),

    # Feedback & Rating APIs
    path('api/feedback/', views.add_feedback, name='add_feedback'),
    path('api/colleges/feedbacks/', views.all_colleges_feedbacks, name='all_colleges_feedbacks'),
    path('api/colleges/ratings/', views.all_colleges_ratings, name='all_colleges_ratings'),
    path('api/college/<int:college_id>/overall/', views.college_overall_feedback, name='college_overall_feedback'),
    path('api/student/<int:student_id>/feedbacks/', views.student_feedbacks, name='student_feedbacks'),

    # REST API Routes
    path('api/', include(router.urls)),

    # OpenAPI Schema & Swagger UI
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]