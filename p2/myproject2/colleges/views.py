from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Avg, Count
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import College, Feedback
from .serializers import CollegeSerializer, FeedbackSerializer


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

    colleges = College.objects.annotate(
        average_rating=Avg('feedbacks__rating'),
        total_reviews=Count('feedbacks')
    )
    feedbacks = Feedback.objects.select_related('college').all().order_by('-created_at')
    return render(request, 'home.html', {
        'colleges': colleges,
        'feedbacks': feedbacks,
    })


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


# --------------------------------------------------
# Feedback & Rating API Views
# --------------------------------------------------

# 1. POST: Submit student feedback to a college
@api_view(['POST'])
def add_feedback(request):
    serializer = FeedbackSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Feedback submitted', 'data': serializer.data}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 2. GET: All feedbacks of ALL colleges
@api_view(['GET'])
def all_colleges_feedbacks(request):
    feedbacks = Feedback.objects.all().order_by('-created_at')
    serializer = FeedbackSerializer(feedbacks, many=True)
    return Response({'total_feedbacks': feedbacks.count(), 'feedbacks': serializer.data})


# 3. GET: Overall feedback + average rating for 1 college
@api_view(['GET'])
def college_overall_feedback(request, college_id):
    try:
        college = College.objects.get(id=college_id)
    except College.DoesNotExist:
        return Response({'error': 'College not found'}, status=status.HTTP_404_NOT_FOUND)

    feedbacks = Feedback.objects.filter(college=college)
    stats = feedbacks.aggregate(
        average_rating=Avg('rating'),
        total_students=Count('id')
    )
    avg = round(stats['average_rating'], 2) if stats['average_rating'] is not None else 0.0

    serializer = FeedbackSerializer(feedbacks, many=True)
    return Response({
        'college_id': college.id,
        'college_name': college.name,
        'average_rating': avg,
        'total_students': stats['total_students'],
        'all_feedbacks': serializer.data
    })


# 4. GET: Average ratings of ALL colleges (sorted high to low)
@api_view(['GET'])
def all_colleges_ratings(request):
    colleges = College.objects.annotate(
        average_rating=Avg('feedbacks__rating'),
        total_students=Count('feedbacks')
    ).order_by('-average_rating')

    data = []
    for c in colleges:
        data.append({
            'college_id': c.id,
            'college_name': c.name,
            'average_rating': round(c.average_rating, 2) if c.average_rating else 0.0,
            'total_students': c.total_students
        })
    return Response(data)


# 5. GET: Feedback given by EACH specific student
@api_view(['GET'])
def student_feedbacks(request, student_id):
    feedbacks = Feedback.objects.filter(student_id=student_id)
    serializer = FeedbackSerializer(feedbacks, many=True)
    return Response({
        'student_id': student_id,
        'count': feedbacks.count(),
        'feedbacks': serializer.data
    })