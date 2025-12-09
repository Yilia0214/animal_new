from aniApp.models import *


def getAllUser():
    return User.objects.all()


def getAniamlInfo():
    return animalInfo.objects.all()


def getAllHistory(userInfo):
    return History.objects.filter(user=userInfo)


def getAllComment():
    return Comment.objects.all()
