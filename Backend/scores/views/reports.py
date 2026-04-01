from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Max, Min, Count, Case, When, IntegerField, Q
from django.shortcuts import render

from ..models import Score
from .utils import handle_db_error


@login_required
@handle_db_error
def reports_page(request):
    return render(request, 'scores/reports.html')


@login_required
def reports_summary(request):
    summary = {
        'chinese': {
            'avg': Score.objects.aggregate(avg=Avg('chinese'))['avg'],
            'max': Score.objects.aggregate(max=Max('chinese'))['max'],
            'min': Score.objects.aggregate(min=Min('chinese'))['min'],
        },
        'math': {
            'avg': Score.objects.aggregate(avg=Avg('math'))['avg'],
            'max': Score.objects.aggregate(max=Max('math'))['max'],
            'min': Score.objects.aggregate(min=Min('math'))['min'],
        },
        'english': {
            'avg': Score.objects.aggregate(avg=Avg('english'))['avg'],
            'max': Score.objects.aggregate(max=Max('english'))['max'],
            'min': Score.objects.aggregate(min=Min('english'))['min'],
        }
    }

    for subject in summary:
        for key in summary[subject]:
            if summary[subject][key] is not None:
                summary[subject][key] = round(float(summary[subject][key]), 1)

    return JsonResponse({'code': 0, 'data': summary})


@login_required
def reports_distribution(request):
    ranges = [
        {'name': '0-60', 'min': 0, 'max': 60},
        {'name': '60-75', 'min': 60, 'max': 75},
        {'name': '75-85', 'min': 75, 'max': 85},
        {'name': '85-100', 'min': 85, 'max': 101},
    ]

    distribution = {}
    subjects = ['chinese', 'math', 'english']

    for subject in subjects:
        distribution[subject] = []
        for r in ranges:
            filter_kwargs = {f'{subject}__gte': r['min'], f'{subject}__lt': r['max']}
            count = Score.objects.filter(**filter_kwargs).count()
            distribution[subject].append({
                'range': r['name'],
                'count': count
            })

    return JsonResponse({'code': 0, 'data': distribution})
