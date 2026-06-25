import numpy as np
import pyecharts.options as opts
from pyecharts.charts import Bar, Line, Pie, HeatMap
from pyecharts.globals import CurrentConfig
import matplotlib as mpl

mpl.rcParams['font.family'] = 'SimHei'
import matplotlib.pyplot as plt
plt.rcParams['axes.unicode_minus'] = False
CurrentConfig.ONLINE_HOST="http://127.0.0.1:8000//assets/"
import pandas as pd

df = pd.read_csv('douyin_dataset.csv',encoding='gbk')
print(df.info())
print(df.head())
print('去重前：', df.shape[0], '行数据')
print('去重后：', df.drop_duplicates().shape[0], '行数据')
print('缺失值总数：', np.sum(df.isnull()))

df['date'] = pd.to_datetime(df['date'])
df['real_time'] = pd.to_datetime(df['real_time'])

#t1
user_city_count = df.groupby(['user_city']).count().sort_values(by=['uid'],ascending=False)
x1 = list(user_city_count.index)
y1 = user_city_count['uid'].tolist()
chart = Bar()
chart.add_xaxis(x1)
chart.add_yaxis('地区使用人数', y1, color='#F6325A', itemstyle_opts={'barBorderRadius':[60, 60, 20, 20]}, label_opts=opts.LabelOpts(position='top'))
chart.set_global_opts(datazoom_opts=opts.DataZoomOpts(range_start=0, range_end=5, orient='horizontal', type_='slider', is_zoom_lock=False, pos_left='1%' ), visualmap_opts=opts.VisualMapOpts(is_show = False, type_='opacity', range_opacity=[0.2, 1]), title_opts=opts.TitleOpts(title="不同地区用户数量分布图",pos_left='40%'), legend_opts=opts.LegendOpts(pos_right='10%',pos_top='2%'))
chart.render("t1.html")

#t2
h_num = round((df.groupby(['H']).count()['uid']/10000),1).tolist()
h = list(df.groupby(['H']).count().index)
chart = Line()
chart.add_xaxis(h)
chart.add_yaxis('观看数/(万)',h_num, areastyle_opts=opts.AreaStyleOpts(color = 'pink',opacity=0.3), itemstyle_opts=opts.ItemStyleOpts(color='green'), label_opts=opts.LabelOpts(font_size=12)),chart.set_global_opts(legend_opts=opts.LegendOpts(pos_right='45%',pos_top='0%'), title_opts=opts.TitleOpts(title="不时间观看数量分布图",pos_left='40%',pos_top='5%'),)
print(chart.render("t2.html"))


#t3
left = df.groupby(['H']).sum()[['finish','like']]
right = df.groupby(['H']).count()['uid']
per = pd.concat([left,right],axis=1)
per['finish_radio'] = round(per['finish']*100/per['uid'],2)
per['like_radio'] = round(per['like']*100/per['uid'],2)
x = list(df.groupby(['H']).count().index)
y1 = per['finish_radio'].tolist()
y2 = per['like_radio'].tolist()
chart1 = Line()
chart1.add_xaxis(x)
chart1.add_yaxis('完播率/%',y1, is_smooth=True, label_opts=opts.LabelOpts(is_show=True), is_symbol_show =True, linestyle_opts=opts.LineStyleOpts(color='red',opacity=0.7,curve=0,width=2,type_= 'solid'))
chart1.set_global_opts(yaxis_opts=opts.AxisOpts(min_=30,max_=50,name='完播率/%'))
chart1.extend_axis(yaxis=opts.AxisOpts(min_=0,max_=1.2,name='点赞率/%'))
chart2 = Line()
chart2.add_xaxis(x)
chart2.add_yaxis('点赞率/%',y2, yaxis_index=1, is_smooth=True, label_opts=opts.LabelOpts(is_show=True), is_symbol_show = True, linestyle_opts=opts.LineStyleOpts(color='green', opacity=0.7, curve=0, width=2, type_= 'solid'))
chart1.overlap(chart2)
chart1.set_global_opts(legend_opts=opts.LegendOpts(pos_right='40%',pos_top='5%'), title_opts=opts.TitleOpts(title="点赞/完播率分布图",pos_left='40%'))
chart1.render("t3.html")


#t4
df['weekday'] = df['date'].dt.weekday
weekly_counts = df.groupby(['weekday']).size().tolist()
while len(weekly_counts) < 7:
    weekly_counts.append(0)
labels = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
data_pairs = list(zip(labels, weekly_counts))
chart = Pie()
chart.add(' ', data_pairs, radius=['40%', '70%'], rosetype='radius', center=['45%', '50%'], label_opts=opts.LabelOpts(is_show=True, formatter="{b}: {c}次"))
chart.set_global_opts(title_opts=opts.TitleOpts(title="一周内播放分布图", pos_left='center'),legend_opts=opts.LegendOpts(pos_right='10%', pos_top='2%', orient='vertical'))
chart.set_global_opts(visualmap_opts=opts.VisualMapOpts(min_=min(weekly_counts), max_=max(weekly_counts), type_='color', range_color=['red', 'blue', 'pink'], is_show=True, pos_top='65%'))
chart.render("t4.html")

a=df.groupby(['channel']).count()['uid']
print(a)

#t5
df.groupby(['channel']).count()['uid']
author_info = df.drop_duplicates(['author_id','item_city'])[['author_id','item_city']]
author_info.info()
author_city_count = author_info.groupby(['item_city']).count().sort_values(by=['author_id'],ascending=False)
x1 = list(author_city_count.index)
y1 = author_city_count['author_id'].tolist()
df.drop_duplicates(['author_id']).shape[0]
chart = Bar()
chart.add_xaxis(x1)
chart.add_yaxis('地区创作者人数', y1, color='#F6325A', itemstyle_opts={'barBorderRadius':[60, 60, 20, 20]})
chart.set_global_opts(datazoom_opts=opts.DataZoomOpts(range_start=0,range_end=5,orient='horizontal',type_='slider',is_zoom_lock=False,  pos_left='1%' ),
visualmap_opts=opts.VisualMapOpts(is_show = False,type_='opacity',range_opacity=[0.2, 1]), legend_opts=opts.LegendOpts(pos_right='10%',pos_top='2%'), title_opts=opts.TitleOpts(title="不同城市创作者分布图",pos_left='40%'))
chart.render('t5.html')


#t7
time = df.drop_duplicates(['item_id'])[['item_id','duration_time']]
time = time.groupby(['duration_time']).count()
x1 = list(time.index)
y1 = time['item_id'].tolist()
chart = Bar()
chart.add_xaxis(x1)
chart.add_yaxis('视频时长对应视频数', y1, color='#1AF5EF', itemstyle_opts={'barBorderRadius':[60, 60, 20, 20]}, label_opts=opts.LabelOpts(font_size=12,  color='black'))
chart.set_global_opts(datazoom_opts=opts.DataZoomOpts(range_start=0, range_end=50, orient='horizontal', type_='slider'), visualmap_opts=opts.VisualMapOpts(max_=100000, min_=200, is_show = False, type_='opacity', range_opacity=[0.4, 1]), legend_opts=opts.LegendOpts(pos_right='10%',pos_top='2%'), title_opts=opts.TitleOpts(title="不同时长作品分布图",pos_left='40%'))
chart.render("t7.html")


#t6
df_cor = df[['finish','like','duration_time','H']]
cor_table = df_cor.corr(method='spearman')
cor_array = np.array(cor_table)
cor_name = list(cor_table.columns)
value = [[i, j, cor_array[i,j]] for i in [3,2,1,0] for j in [0,1,2,3]]
heat = HeatMap()
heat.add_xaxis(cor_name)
heat.add_yaxis("",cor_name,value,label_opts=opts.LabelOpts(is_show=True,position="inside" ))
heat.set_global_opts(visualmap_opts=opts.VisualMapOpts(is_show=True, max_=0.08, range_color=["#1AF5EF", "#F6325A", "#000000"]), title_opts=opts.TitleOpts(title="视频相关性分析结果"))
heat.render('t6.html')


#t8
temp = df['date'].tolist()
puv = df.groupby(['date']).agg({'uid':'nunique','item_id':'count'})
time = puv.index.tolist()
lc = []
for i in range(len(time) - 7):
    bef = set(list(df[df['date'] == time[i]]['uid']))
    aft = set(list(df[df['date'] == time[i + 7]]['uid']))
    stay = bef & aft
    per = round(100 * len(stay) / len(bef), 2)
    lc.append(per)
lc1 = []
for i in range(len(time) - 1):
    bef = set(list(df[df['date'] == time[i]]['uid']))
    aft = set(list(df[df['date'] == time[i + 1]]['uid']))
    stay = bef & aft
    per = round(100 * len(stay) / len(bef), 2)
    lc1.append(per)
x7 = time[0:-7]
chart1 = Line()
chart1.add_xaxis(x7)
chart1.add_yaxis('七日留存率/%',lc,is_smooth=True,label_opts=opts.LabelOpts(is_show=False),is_symbol_show = False,
      linestyle_opts=opts.LineStyleOpts(color='#F6325A',opacity=.7,curve=0,width=2,type_= 'solid' ))
chart1.set_global_opts(legend_opts=opts.LegendOpts(pos_right='10%',pos_top='2%'),
      title_opts=opts.TitleOpts(title="用户留存率分布图",pos_left='40%'),)
chart1.render("t8.html")


#t9
import statsmodels.api as sm
import matplotlib.pyplot as plt
X = df[['duration_time']]
y1 = df['finish']
y2 = df['like']
X = sm.add_constant(X)
model1 = sm.OLS(y1, X).fit()
model2 = sm.OLS(y2, X).fit()
print(model1.summary())
print(model2.summary())
plt.figure(figsize=(10, 6))
plt.subplot(1, 2, 1)
plt.scatter(df['duration_time'], df['finish'], color='blue', label='完播率')
plt.plot(df['duration_time'], model1.predict(X), color='red', label='回归线')
plt.xlabel('视频长度 (秒)')
plt.ylabel('完播率 (%)')
plt.title('视频长度与完播率的关系')
plt.legend()
plt.subplot(1, 2, 2)
plt.scatter(df['duration_time'], df['like'], color='green', label='点赞率')
plt.plot(df['duration_time'], model2.predict(X), color='orange', label='回归线')
plt.xlabel('视频长度 (秒)')
plt.ylabel('点赞率 (%)')
plt.title('视频长度与点赞率的关系')
plt.legend()
plt.tight_layout()
plt.show()

