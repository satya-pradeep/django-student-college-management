import requests
from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student, College
from .serializers import StudentSerializer

P2_BASE_URL = "http://127.0.0.1:8001"


# 1. REST API CRUD ViewSet (Powers Swagger)
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


# 2. HTML Template CRUD Views
def index(request):
    if request.method == 'POST':
        # Check if this POST came from the Feedback form
        if request.POST.get('action') == 'feedback':
            student_id = request.POST.get('student_id')
            college_id = request.POST.get('college_id')
            rating = request.POST.get('rating')
            comment = request.POST.get('comment')
            try:
                student = Student.objects.get(id=student_id)
                payload = {
                    'college': int(college_id),
                    'student_id': student.id,
                    'student_name': student.name,
                    'rating': int(rating),
                    'comment': comment,
                }
                requests.post(f"{P2_BASE_URL}/api/feedback/", json=payload, timeout=5)
            except (Student.DoesNotExist, ValueError, requests.exceptions.RequestException):
                pass
            return redirect('/')

        # Otherwise, it came from the Add Student form
        Student.objects.create(
            name=request.POST.get('name'),
            age=request.POST.get('age'),
            course=request.POST.get('course'),
            code=request.POST.get('code') or None,
        )
        return redirect('/')

    students = Student.objects.all()
    colleges = College.objects.using('college_db').all()

    # Map code -> College object (e.g., {'VS01': <College: GITAM>, ...})
    college_map = {c.code: c for c in colleges}

    # Attach college info to each student
    for s in students:
        s.college_info = college_map.get(s.code)

    # Calculate student counts per college
    college_counts = []
    for college in colleges:
        count = Student.objects.filter(code=college.code).count()
        college_counts.append({
            'id': college.id,
            'name': college.name,
            'code': college.code,
            'location': college.location,
            'total_students': count,
        })

    return render(request, 'students/index.html', {
        'students': students,
        'college_counts': college_counts,
    })


def update_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    colleges = College.objects.using('college_db').all()

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.course = request.POST.get('course')
        student.code = request.POST.get('code') or None
        student.save()
        return redirect('/')

    return render(request, 'students/update.html', {
        'student': student,
        'colleges': colleges,
    })


def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect('/')


# --------------------------------------------------
# 3. Student Feedback API Views (Calls p2 on port 8001)
# --------------------------------------------------

# POST: Student in p1 gives feedback to a college in p2
@api_view(['POST'])
def submit_college_feedback(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'}, status=404)

    payload = {
        'college': request.data.get('college'),
        'student_id': student.id,
        'student_name': student.name,
        'rating': request.data.get('rating'),
        'comment': request.data.get('comment'),
    }
    try:
        res = requests.post(f"{P2_BASE_URL}/api/feedback/", json=payload, timeout=5)
        return Response(res.json(), status=res.status_code)
    except requests.exceptions.RequestException as e:
        return Response({'error': f'Could not reach p2 server: {str(e)}'}, status=503)


# GET: View all feedbacks given by this specific student
@api_view(['GET'])
def my_feedbacks(request, student_id):
    try:
        res = requests.get(f"{P2_BASE_URL}/api/student/{student_id}/feedbacks/", timeout=5)
        return Response(res.json(), status=res.status_code)
    except requests.exceptions.RequestException as e:
        return Response({'error': f'Could not reach p2 server: {str(e)}'}, status=503)