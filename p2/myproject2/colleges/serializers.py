from rest_framework import serializers
from .models import College, Feedback

class CollegeSerializer(serializers.ModelSerializer):
    class Meta:
        model = College
        fields = '__all__'


class FeedbackSerializer(serializers.ModelSerializer):
    college_name = serializers.ReadOnlyField(source='college.name')

    class Meta:
        model = Feedback
        fields = ['id', 'college', 'college_name', 'student_id', 'student_name', 'rating', 'comment', 'created_at']