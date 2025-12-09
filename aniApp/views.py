import random

from django.shortcuts import render, redirect
from aniApp.models import *
from django.http import HttpResponseRedirect
from django.contrib import messages
from django.conf import settings

from model.pred import predAni
from utils.getChartData import *
from utils.getPublicData import *
import os


# Create your views here.
def home(request):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    maxType, maxTitle, mostName = HomeFoundPage()
    categoryDic = getAllCategoryList()
    xData, yData = getBarAnimal()
    titleDic = getAllTitleList()
    indexPideData,maxPreType = getUserHistory(userInfo)
    return render(request, 'index.html', {
        'userInfo': userInfo,
        'maxType': maxType,
        'maxTitle': maxTitle,
        'mostName': mostName,
        'categoryDic': categoryDic,
        'xData': xData,
        'yData': yData,
        'titleDic': titleDic,
        'indexPideData': indexPideData,
        'maxPreType': maxPreType,
    })


def table(request):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    if request.method == "POST":
        tableData = list(animalInfo.objects.filter(title__contains=request.POST.get('title')))
    else:
        tableData = random.sample(list(animalInfo.objects.all()), 50)
    return render(request, 'table.html', {
        'userInfo': userInfo,
        'tableData': tableData,
    })


def category(request, title):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    categoryDic = getAllCategoryList()
    categoryInfo = ''
    for c in categoryDic:
        if c['title'] == title: categoryInfo = c
    dataList = getAniamlInfo()

    def is_category(c):
        return c.category == title

    dataList = list(filter(is_category, dataList))
    return render(request, 'category.html', {
        'userInfo': userInfo,
        'categoryInfo': categoryInfo,
        'dataList': dataList,
    })


def detail(request):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    if request.method == 'POST':
        id = request.session.get('detailId')
        try:
            animalList = animalInfo.objects.filter(id=id)[0]
        except:
            pass
        Comment.objects.create(user=userInfo, animal=animalList, content=request.POST.get('content'))
    else:
        id = request.GET.get('id')
        id = int(id)
        request.session['detailId'] = id
        try:
            animalList = animalInfo.objects.filter(id=id)[0]
        except:
            pass
    CommentList = Comment.objects.filter(animal=animalList)
    return render(request, 'detail.html', {
        'userInfo': userInfo,
        'animalList': animalList,
        'animalId': id,
        'CommentList': CommentList,
    })


def editPassword(request):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    if request.method == 'POST':
        res = changePassword(request.POST, userInfo)
        if res != None:
            messages.error(request, res)
            return HttpResponseRedirect('/aniApp/editPassword/')
        userInfo = User.objects.get(username=username)
        messages.success(request, '修改成功')

    return render(request, 'editPassword.html', {
        'userInfo': userInfo,
    })


def editProfile(request):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    if request.method == 'POST':
        changeSelInfo(request.POST, request.FILES, username=username)
        userInfo = User.objects.get(username=username)
        messages.success(request, '修改成功')

    return render(request, 'editProfile.html', {
        'userInfo': userInfo,
    })


def model(request):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    if request.method == 'POST':
        upload_file = request.FILES['img']
        save_path = os.path.join(settings.MEDIA_ROOT, 'upload', upload_file.name)
        with open(save_path, 'wb') as destination:
            for chunk in upload_file.chunks():
                destination.write(chunk)
        preTitle = predAni('./media/upload/' + upload_file.name)
        History.objects.create(aniTitle=preTitle, user=userInfo)
        try:
            animalOne = animalInfo.objects.filter(title=preTitle)[0]
            return redirect('/aniApp/detail?id=' + str(animalOne.id))
        except:
            return redirect('/aniApp/model/')
    return render(request, 'model.html', {
        'userInfo': userInfo,
    })

def animalCloud(request):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)

    return render(request, 'animalCloud.html', {
        'userInfo': userInfo,
    })

def login(request):
    if request.method == 'GET':
        return render(request, 'login.html', {})
    else:
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            user = User.objects.get(username=username, password=password)
            request.session['username'] = username
            return redirect('/aniApp/home/')
        except:
            messages.error(request, '请输入正确的用户名与密码进行登录')
            return HttpResponseRedirect('/aniApp/login/')


def register(request):
    if request.method == "GET":
        return render(request, 'register.html', {})
    else:
        username = request.POST.get('username')
        password = request.POST.get('password')
        ckdPassword = request.POST.get('ckdPassword')
        try:
            User.objects.get(username=username)
            message = '用户已存在'
            messages.error(request, message)
            return HttpResponseRedirect('/aniApp/register/')
        except:
            if not username or not password or not ckdPassword:
                message = '请输入完整数据进行注册'
                messages.error(request, message)
                return HttpResponseRedirect('/aniApp/register/')
            elif password != ckdPassword:
                message = '两次密码输入不一致，请重新输入'
                messages.error(request, message)
                return HttpResponseRedirect('/aniApp/register/')
            else:
                User.objects.create(username=username, password=password)
                messages.success(request, '注册成功')
                return HttpResponseRedirect('/aniApp/login/')


def logOut(request):
    request.session.clear()
    return redirect('login')
