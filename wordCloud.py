import jieba
import numpy as np
from PIL import Image
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import pymysql


# 连接数据库获取字段数据
# 通过jieba库获取词组
# 生成词云图
# plt绘制词云图

def get_img(field, targetImageSrc, resImageSrc):
    # 数据库连接配置
    conn = pymysql.connect(host='localhost', user='root', password="123456", database='design_animal', port=3306,
                           charset='utf8mb4')
    cursor = conn.cursor()

    # 使用参数化查询防止SQL注入
    sql = f"SELECT `{field}` FROM `animalInfo`"
    cursor.execute(sql)
    data = cursor.fetchall()

    text = ''
    for row in data:
        text += row[0]

    cursor.close()
    conn.close()

    # 使用jieba进行分词
    data_cut = jieba.cut(text, cut_all=False)
    string = ' '.join(data_cut)  # 分词结果之间用空格分隔

    # 词云图生成
    img = Image.open(targetImageSrc)
    img_arr = np.array(img)
    wc = WordCloud(
        background_color='white',
        font_path='STHUPO.TTF',
        mask=img_arr
    )
    wc.generate_from_text(string)

    # 绘制
    plt.figure(figsize=(10, 8))  # 设置图像大小
    plt.imshow(wc, interpolation='bilinear')  # 使用双线性插值
    plt.axis('off')
    # 保存图像
    plt.savefig(resImageSrc, dpi=800, bbox_inches='tight', pad_inches=-0.1)  # pad_inches 不应该是负值
    plt.show()  # 在屏幕上显示图像

get_img('effect', 'static/love.jpg', 'static/cloudImg/descCloud')
