from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from students import views

router = DefaultRouter()
router.register(r'students', views.StudentViewSet, basename='student')

urlpatterns = [
    path('admin/', admin.site.urls),

    # HTML Template Routes
    path('', views.index, name='home'),
    path('update/<int:pk>/', views.update_student, name='update_student'),
    path('delete/<int:pk>/', views.delete_student, name='delete_student'),

    # Student Feedback Routes (forwards to p2)
    path('api/student/<int:student_id>/give-feedback/', views.submit_college_feedback, name='submit_college_feedback'),
    path('api/student/<int:student_id>/my-feedbacks/', views.my_feedbacks, name='my_feedbacks'),

    # API & Swagger Documentation Routes
    path('api/', include(router.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]