from django.shortcuts import render
from .models import Assignment


def dashboard(request):
    assignments = Assignment.objects.all()

    context = {
        'assignments': assignments,
    }

    return render(request, 'assignments/dashboard.html', context)