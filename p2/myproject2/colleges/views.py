from django.shortcuts import render, redirect, get_object_or_404
from .models import College
from rest_framework import viewsets
from .serializers import CollegeSerializer

class CollegeViewSet(viewsets.ModelViewSet):
    queryset = College.objects.all()
    serializer_class = CollegeSerializer

def home(request):
    if request.method == 'POST':
        College.objects.create(
            name=request.POST.get('name'),
            code=request.POST.get('code'),
            location=request.POST.get('location')
        )
        return redirect('home')

    colleges = College.objects.all()
    return render(request, 'home.html', {'colleges': colleges})

def edit_college(request, id):
    college = get_object_or_404(College, id=id)
    if request.method == 'POST':
        college.name = request.POST.get('name')
        college.code = request.POST.get('code')
        college.location = request.POST.get('location')
        college.save()
        return redirect('home')
    return render(request, 'edit_college.html', {'college': college})

def delete_college(request, id):
    college = get_object_or_404(College, id=id)
    if request.method == 'POST':
        college.delete()
    return redirect('home')