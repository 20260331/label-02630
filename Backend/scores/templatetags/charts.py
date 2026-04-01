"""ECharts图表模板标签"""
from django import template
from django.utils.safestring import mark_safe
import json

register = template.Library()


@register.simple_tag
def subject_summary_chart(chart_id):
    """生成科目汇总统计图表配置"""
    config = {
        'title': {
            'text': '各科目成绩统计',
            'left': 'center',
            'textStyle': {
                'fontSize': 16,
                'fontWeight': 600,
                'color': '#1e293b'
            }
        },
        'tooltip': {
            'trigger': 'axis',
            'axisPointer': {
                'type': 'shadow'
            }
        },
        'legend': {
            'data': ['平均分', '最高分', '最低分'],
            'bottom': 0
        },
        'grid': {
            'left': '3%',
            'right': '4%',
            'bottom': '15%',
            'containLabel': True
        },
        'xAxis': {
            'type': 'category',
            'data': [],
            'axisLabel': {
                'fontSize': 12
            }
        },
        'yAxis': {
            'type': 'value',
            'min': 0,
            'max': 100,
            'axisLabel': {
                'fontSize': 12
            }
        },
        'series': [
            {
                'name': '平均分',
                'type': 'bar',
                'data': [],
                'itemStyle': {
                    'color': '#6366f1'
                },
                'barWidth': '25%'
            },
            {
                'name': '最高分',
                'type': 'bar',
                'data': [],
                'itemStyle': {
                    'color': '#10b981'
                },
                'barWidth': '25%'
            },
            {
                'name': '最低分',
                'type': 'bar',
                'data': [],
                'itemStyle': {
                    'color': '#f43f5e'
                },
                'barWidth': '25%'
            }
        ]
    }
    
    return mark_safe(f"""
    <div id="{chart_id}" style="width: 100%; height: 350px;"></div>
    <script>
    document.addEventListener('DOMContentLoaded', function() {{
        var chartDom = document.getElementById('{chart_id}');
        var myChart = echarts.init(chartDom);
        var option = {json.dumps(config)};
        
        fetch('/api/reports/summary/')
            .then(response => response.json())
            .then(result => {{
                if (result.status === 'success') {{
                    option.xAxis.data = result.data.subjects;
                    option.series[0].data = result.data.averages;
                    option.series[1].data = result.data.max_scores;
                    option.series[2].data = result.data.min_scores;
                    myChart.setOption(option);
                }}
            }});
        
        window.addEventListener('resize', function() {{
            myChart.resize();
        }});
    }});
    </script>
    """)


@register.simple_tag
def score_distribution_chart(chart_id):
    """生成成绩分布直方图配置"""
    config = {
        'title': {
            'text': '全校成绩分布',
            'left': 'center',
            'textStyle': {
                'fontSize': 16,
                'fontWeight': 600,
                'color': '#1e293b'
            }
        },
        'tooltip': {
            'trigger': 'axis',
            'axisPointer': {
                'type': 'shadow'
            }
        },
        'grid': {
            'left': '3%',
            'right': '4%',
            'bottom': '10%',
            'containLabel': True
        },
        'xAxis': {
            'type': 'category',
            'data': [],
            'axisLabel': {
                'fontSize': 12
            },
            'name': '分数段',
            'nameLocation': 'middle',
            'nameGap': 30
        },
        'yAxis': {
            'type': 'value',
            'axisLabel': {
                'fontSize': 12
            },
            'name': '人数',
            'nameLocation': 'middle',
            'nameGap': 40
        },
        'series': [
            {
                'name': '人数',
                'type': 'bar',
                'data': [],
                'barWidth': '60%',
                'itemStyle': {
                    'color': {
                        'type': 'linear',
                        'x': 0,
                        'y': 0,
                        'x2': 0,
                        'y2': 1,
                        'colorStops': [
                            {'offset': 0, 'color': '#6366f1'},
                            {'offset': 1, 'color': '#0ea5e9'}
                        ]
                    },
                    'borderRadius': [8, 8, 0, 0]
                }
            }
        ]
    }
    
    return mark_safe(f"""
    <div id="{chart_id}" style="width: 100%; height: 350px;"></div>
    <script>
    document.addEventListener('DOMContentLoaded', function() {{
        var chartDom = document.getElementById('{chart_id}');
        var myChart = echarts.init(chartDom);
        var option = {json.dumps(config)};
        
        fetch('/api/reports/distribution/')
            .then(response => response.json())
            .then(result => {{
                if (result.status === 'success') {{
                    option.xAxis.data = result.data.labels;
                    option.series[0].data = result.data.distribution;
                    myChart.setOption(option);
                }}
            }});
        
        window.addEventListener('resize', function() {{
            myChart.resize();
        }});
    }});
    </script>
    """)
