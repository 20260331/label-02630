from django import template
from django.utils.safestring import mark_safe
import json

register = template.Library()


@register.simple_tag
def subject_summary_chart(chart_id):
    option = {
        'tooltip': {
            'trigger': 'axis',
            'axisPointer': {'type': 'shadow'}
        },
        'legend': {
            'data': ['平均分', '最高分', '最低分'],
            'top': 10
        },
        'grid': {
            'left': '3%',
            'right': '4%',
            'bottom': '3%',
            'containLabel': True
        },
        'xAxis': {
            'type': 'category',
            'data': ['语文', '数学', '英语'],
            'axisLabel': {
                'fontSize': 14
            }
        },
        'yAxis': {
            'type': 'value',
            'min': 0,
            'max': 100,
            'axisLabel': {
                'formatter': '{value} 分'
            }
        },
        'series': [
            {
                'name': '平均分',
                'type': 'bar',
                'itemStyle': {
                    'color': '#6366f1'
                },
                'data': []
            },
            {
                'name': '最高分',
                'type': 'bar',
                'itemStyle': {
                    'color': '#10b981'
                },
                'data': []
            },
            {
                'name': '最低分',
                'type': 'bar',
                'itemStyle': {
                    'color': '#f43f5e'
                },
                'data': []
            }
        ]
    }

    option_json = json.dumps(option, ensure_ascii=False)

    html = f'''
    <div id="{chart_id}" style="width: 100%; height: 350px;"></div>
    <script>
    (function() {{
        function initChart() {{
            var chartDom = document.getElementById('{chart_id}');
            var myChart = echarts.init(chartDom);
            var option = {option_json};
            
            fetch('/api/reports/summary/')
                .then(response => response.json())
                .then(result => {{
                    var data = result.data;
                    option.series[0].data = [data.chinese.avg, data.math.avg, data.english.avg];
                    option.series[1].data = [data.chinese.max, data.math.max, data.english.max];
                    option.series[2].data = [data.chinese.min, data.math.min, data.english.min];
                    myChart.setOption(option);
                }});
                
            window.addEventListener('resize', function() {{
                myChart.resize();
            }});
        }}
        
        if (typeof echarts !== 'undefined') {{
            initChart();
        }} else {{
            var interval = setInterval(function() {{
                if (typeof echarts !== 'undefined') {{
                    clearInterval(interval);
                    initChart();
                }}
            }}, 50);
        }}
    }})();
    </script>
    '''
    return mark_safe(html)


@register.simple_tag
def score_distribution_chart(chart_id):
    option = {
        'tooltip': {
            'trigger': 'axis',
            'axisPointer': {'type': 'shadow'}
        },
        'legend': {
            'data': ['语文', '数学', '英语'],
            'top': 10
        },
        'grid': {
            'left': '3%',
            'right': '4%',
            'bottom': '3%',
            'containLabel': True
        },
        'xAxis': {
            'type': 'category',
            'data': ['0-60', '60-75', '75-85', '85-100'],
            'axisLabel': {
                'fontSize': 14
            },
            'name': '分数段'
        },
        'yAxis': {
            'type': 'value',
            'name': '人数',
            'minInterval': 1
        },
        'series': [
            {
                'name': '语文',
                'type': 'bar',
                'itemStyle': {
                    'color': '#6366f1'
                },
                'data': []
            },
            {
                'name': '数学',
                'type': 'bar',
                'itemStyle': {
                    'color': '#10b981'
                },
                'data': []
            },
            {
                'name': '英语',
                'type': 'bar',
                'itemStyle': {
                    'color': '#f59e0b'
                },
                'data': []
            }
        ]
    }

    option_json = json.dumps(option, ensure_ascii=False)

    html = f'''
    <div id="{chart_id}" style="width: 100%; height: 350px;"></div>
    <script>
    (function() {{
        function initChart() {{
            var chartDom = document.getElementById('{chart_id}');
            var myChart = echarts.init(chartDom);
            var option = {option_json};
            
            fetch('/api/reports/distribution/')
                .then(response => response.json())
                .then(result => {{
                    var data = result.data;
                    option.series[0].data = data.chinese.map(item => item.count);
                    option.series[1].data = data.math.map(item => item.count);
                    option.series[2].data = data.english.map(item => item.count);
                    myChart.setOption(option);
                }});
                
            window.addEventListener('resize', function() {{
                myChart.resize();
            }});
        }}
        
        if (typeof echarts !== 'undefined') {{
            initChart();
        }} else {{
            var interval = setInterval(function() {{
                if (typeof echarts !== 'undefined') {{
                    clearInterval(interval);
                    initChart();
                }}
            }}, 50);
        }}
    }})();
    </script>
    '''
    return mark_safe(html)
