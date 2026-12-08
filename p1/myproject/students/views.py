from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import viewsets
from rest_framework.response import Response
from .models import Student, College
from .serializers import StudentSerializer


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