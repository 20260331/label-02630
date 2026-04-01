"""成绩统计报表视图"""
from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Max, Min, Count, Q
from django.db import OperationalError
import logging

from ..models import Score

logger = logging.getLogger('scores')


@login_required
def reports_page(request):
    """成绩报表页面"""
    return render(request, 'scores/reports.html')


@login_required
def reports_summary(request):
    """获取各科目平均分、最高分、最低分的API"""
    try:
        scores = Score.objects.all()
        
        if not scores.exists():
            return JsonResponse({
                'success': True,
                'data': {
                    'chinese': {'avg': 0, 'max': 0, 'min': 0},
                    'math': {'avg': 0, 'max': 0, 'min': 0},
                    'english': {'avg': 0, 'max': 0, 'min': 0}
                }
            })
        
        stats = scores.aggregate(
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
            'chinese': {
                'avg': round(float(stats['chinese_avg'] or 0), 1),
                'max': float(stats['chinese_max'] or 0),
                'min': float(stats['chinese_min'] or 0)
            },
            'math': {
                'avg': round(float(stats['math_avg'] or 0), 1),
                'max': float(stats['math_max'] or 0),
                'min': float(stats['math_min'] or 0)
            },
            'english': {
                'avg': round(float(stats['english_avg'] or 0), 1),
                'max': float(stats['english_max'] or 0),
                'min': float(stats['english_min'] or 0)
            }
        }
        
        return JsonResponse({
            'success': True,
            'data': data
        })
    except OperationalError as e:
        logger.error(f'获取成绩统计失败: {e}')
        return JsonResponse({
            'success': False,
            'error': '数据库操作失败'
        }, status=500)


@login_required
def reports_distribution(request):
    """获取成绩分布的API"""
    try:
        scores = Score.objects.all()
        
        if not scores.exists():
            return JsonResponse({
                'success': True,
                'data': {
                    '0-60': 0,
                    '60-75': 0,
                    '75-85': 0,
                    '85-100': 0
                }
            })
        
        data = {
            '0-60': 0,
            '60-75': 0,
            '75-85': 0,
            '85-100': 0
        }
        
        for score in scores:
            for subject_score in [score.chinese, score.math, score.english]:
                s = float(subject_score)
                if s < 60:
                    data['0-60'] += 1
                elif s < 75:
                    data['60-75'] += 1
                elif s < 85:
                    data['75-85'] += 1
                else:
                    data['85-100'] += 1
        
        return JsonResponse({
            'success': True,
            'data': data
        })
    except OperationalError as e:
        logger.error(f'获取成绩分布失败: {e}')
        return JsonResponse({
            'success': False,
            'error': '数据库操作失败'
        }, status=500)
