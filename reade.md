# 使用须知

## 创建APP，使项目规范化
python manage.py startapp aniApp

python manage.py makemigrations

python manage.py migrate

## 识别算法
训练模型(使用Tensorflow和keras构建并训练一个用于图像分类的卷积神经网络CNN模型)
    数据预处理
    加载训练数据集
    获取一个批量的图像和标签
    模型训练

若生成词云图遇见报错类似 Only supported for TrueType fonts
证明wordcloud版本过高 使用如下命令重新安装 pip install wordcloud==1.8.1 -i https://pypi.tuna.tsinghua.edu.cn/simple

# 创建管理员账号
python manage.py createsuperuser
