from django.db import models

# Create your models here.

class animalInfo(models.Model):
    id = models.AutoField('id',primary_key=True)
    title = models.CharField('动物名',max_length=255,default='')
    category = models.CharField('动物类别名',max_length=255,default='')
    desc = models.CharField('动物描述',max_length=255,default='')
    effect = models.CharField('动物简介',max_length=255,default='')
    img = models.FileField('动物图片',upload_to='aniPicture',default='')
    creatTime = models.DateField('创建时间',max_length=255,default='')

    class Meta:
        verbose_name = '动物数据'
        verbose_name_plural = verbose_name
        db_table = 'animalInfo'


class User(models.Model):
    id = models.AutoField('id',primary_key=True)
    username = models.CharField('用户名',max_length=255,default='')
    password = models.CharField('密码',max_length=255,default='')
    address = models.CharField('地址',max_length=255,default='')
    avatar = models.FileField('个人头像',upload_to='avatar',default='avatar/default.png')
    textarea = models.CharField('个人简介',max_length=255,default='')
    creatTime = models.DateField('创建时间',auto_now_add=True)

    class Meta:
        verbose_name = '用户数据'
        verbose_name_plural = verbose_name
        db_table = 'user'


class History(models.Model):
    id = models.AutoField('id', primary_key=True)
    aniTitle = models.CharField('动物名称', max_length=255, default='')
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    createTime = models.DateField('创建时间',auto_now_add=True)

    class Meta:
        verbose_name = '识别历史'
        verbose_name_plural = verbose_name
        db_table = 'history'


class Comment(models.Model):
    id = models.AutoField('id', primary_key=True)
    animal = models.ForeignKey(animalInfo,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    content = models.CharField('评论内容',max_length=255,default='')
    createTime = models.DateField('创建时间',auto_now_add=True)

    class Meta:
        verbose_name = '评论内容'
        verbose_name_plural = verbose_name
        db_table = 'comment'