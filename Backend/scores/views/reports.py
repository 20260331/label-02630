"""报表视图和API"""
from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.db import OperationalError
from django.db.models import Avg, Max, Min, Count, Case, When, IntegerField
import logging

from ..models import Score
from .utils import handle_db_error

logger = logging.getLogger('scores')


@login_required
@handle_db_error
def report_list(request):
    """成绩报表页面"""
    return render(request, 'scores/reports.html')


@login_required
def api_reports_summary(request):
    """各科目汇总统计API"""
    try:
        summary = Score.objects.aggregate(
            chinese_avg=Avg('chinese'),
            chinese_max=Max('chinese'),
            chinese_min=Min('chinese'),
            math_avg=Avg('math'),
            math_max=Max('math'),
            math_min=Min('math'),
            english_avg=Avg('english'),
            english_max=Max('english'),
            english_min=Min('english'),
        )
        
        data = {
            'subjects': ['语文', '数学', '英语'],
            'averages': [
                round(float(summary['chinese_avg'] or 0), 1),
                round(float(summary['math_avg'] or 0), 1),
                round(float(summary['english_avg'] or 0), 1),
            ],
            'max_scores': [
                round(float(summary['chinese_max'] or 0), 1),
                round(float(summary['math_max'] or 0), 1),
                round(float(summary['english_max'] or 0), 1),
            ],
            'min_scores': [
                round(float(summary['chinese_min'] or 0), 1),
                round(float(summary['math_min'] or 0), 1),
                round(float(summary['english_min'] or 0), 1),
            ]
        }
        return JsonResponse({'status': 'success', 'data': data})
    except OperationalError as e:
        logger.error(f'成绩统计汇总API错误: {e}')
        return JsonResponse({'status': 'error', 'message': '数据加载失败'}, status=500)


@login_required
def api_reports_distribution(request):
    """成绩分布统计API"""
    try:
        ranges = [
            (0, 60, '0-60'),
            (60, 75, '60-75'),
            (75, 85, '75-85'),
            (85, 101, '85-100'),
        ]
        
        distribution = []
        labels = []
        
        for min_score, max_score, label in ranges:
            labels.append(label)
            count = 0
            for score in Score.objects.all():
                if min_score <= float(score.chinese) < max_score:
                    count += 1
                if min_score <= float(score.math) < max_score:
                    count += 1
                if min_score <= float(score.english) < max_score:
                    count += 1
            distribution.append(count)
        
        data = {
            'labels': labels,
            'distribution': distribution
        }
        return JsonResponse({'status': 'success', 'data': data})
    except OperationalError as e:
        logger.error(f'成绩分布统计API错误: {e}')
        return JsonResponse({'status': 'error', 'message': '数据加载失败'}, status=500)
