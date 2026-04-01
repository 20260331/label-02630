"""ECharts 图表模板标签"""
from django import template
from django.utils.safestring import mark_safe
import json

register = template.Library()


@register.simple_tag
def echarts_cdn():
    """引入 ECharts 5.x CDN"""
    return mark_safe('<script src="https://cdn.jsdelivr.net/npm/echarts@5.4.3/dist/echarts.min.js"></script>')


@register.simple_tag
def subject_stats_chart(chart_id):
    """生成科目统计图表的 ECharts 配置和初始化代码"""
    script = f'''
    <div id="{chart_id}" style="width: 100%; height: 400px;"></div>
    <script>
        function init{chart_id}() {{
            var chartDom = document.getElementById('{chart_id}');
            var myChart = echarts.init(chartDom);
            var option;

            fetch('/api/reports/summary/')
                .then(response => response.json())
                .then(data => {{
                    if (data.success) {{
                        var stats = data.data;
                        option = {{
                            title: {{
                                text: '各科目成绩统计',
                                left: 'center'
                            }},
                            tooltip: {{
                                trigger: 'axis',
                                axisPointer: {{
                                    type: 'shadow'
                                }}
                            }},
                            legend: {{
                                data: ['平均分', '最高分', '最低分'],
                                top: 40
                            }},
                            grid: {{
                                left: '3%',
                                right: '4%',
                                bottom: '3%',
                                top: 100,
                                containLabel: true
                            }},
                            xAxis: {{
                                type: 'category',
                                data: ['语文', '数学', '英语']
                            }},
                            yAxis: {{
                                type: 'value',
                                min: 0,
                                max: 100
                            }},
                            series: [
                                {{
                                    name: '平均分',
                                    type: 'bar',
                                    data: [stats.chinese.avg, stats.math.avg, stats.english.avg],
                                    itemStyle: {{
                                        color: '#6366f1'
                                    }}
                                }},
                                {{
                                    name: '最高分',
                                    type: 'bar',
                                    data: [stats.chinese.max, stats.math.max, stats.english.max],
                                    itemStyle: {{
                                        color: '#0ea5e9'
                                    }}
                                }},
                                {{
                                    name: '最低分',
                                    type: 'bar',
                                    data: [stats.chinese.min, stats.math.min, stats.english.min],
                                    itemStyle: {{
                                        color: '#f43f5e'
                                    }}
                                }}
                            ]
                        }};
                        option && myChart.setOption(option);
                    }}
                }})
                .catch(error => {{
                    console.error('加载数据失败:', error);
                }});

            window.addEventListener('resize', function() {{
                myChart.resize();
            }});
        }}
        document.addEventListener('DOMContentLoaded', init{chart_id});
    </script>
    '''
    return mark_safe(script)


@register.simple_tag
def score_distribution_chart(chart_id):
    """生成成绩分布直方图的 ECharts 配置和初始化代码"""
    script = f'''
    <div id="{chart_id}" style="width: 100%; height: 400px;"></div>
    <script>
        function init{chart_id}() {{
            var chartDom = document.getElementById('{chart_id}');
            var myChart = echarts.init(chartDom);
            var option;

            fetch('/api/reports/distribution/')
                .then(response => response.json())
                .then(data => {{
                    if (data.success) {{
                        var dist = data.data;
                        option = {{
                            title: {{
                                text: '全校成绩分布直方图',
                                left: 'center'
                            }},
                            tooltip: {{
                                trigger: 'axis',
                                axisPointer: {{
                                    type: 'shadow'
                                }}
                            }},
                            grid: {{
                                left: '3%',
                                right: '4%',
                                bottom: '3%',
                                top: 80,
                                containLabel: true
                            }},
                            xAxis: {{
                                type: 'category',
                                data: ['0-60', '60-75', '75-85', '85-100'],
                                axisLabel: {{
                                    interval: 0
                                }}
                            }},
                            yAxis: {{
                                type: 'value',
                                name: '人次'
                            }},
                            series: [
                                {{
                                    name: '人数',
                                    type: 'bar',
                                    data: [dist['0-60'], dist['60-75'], dist['75-85'], dist['85-100']],
                                    itemStyle: {{
                                        color: function(params) {{
                                            var colors = ['#f43f5e', '#f59e0b', '#0ea5e9', '#10b981'];
                                            return colors[params.dataIndex];
                                        }}
                                    }},
                                    barWidth: '60%',
                                    label: {{
                                        show: true,
                                        position: 'top'
                                    }}
                                }}
                            ]
                        }};
                        option && myChart.setOption(option);
                    }}
                }})
                .catch(error => {{
                    console.error('加载数据失败:', error);
                }});

            window.addEventListener('resize', function() {{
                myChart.resize();
            }});
        }}
        document.addEventListener('DOMContentLoaded', init{chart_id});
    </script>
    '''
    return mark_safe(script)
