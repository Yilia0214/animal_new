from utils.getPublicData import *
from collections import Counter


def getAllCategoryList():
    dataList = getAniamlInfo()
    categoryDic = {}
    for data in dataList:
        if categoryDic.get(data.category, -1) == -1:
            categoryDic[data.category] = data.img

    result = []
    for k, v in categoryDic.items():
        result.append({
            'title': k,
            'img': v
        })
    return result


def getAllTitleList():
    dataList = getAniamlInfo()
    categoryDic = {}
    for data in dataList:
        if categoryDic.get(data.title, -1) == -1:
            categoryDic[data.title] = data.img

    result = []
    for k, v in categoryDic.items():
        result.append({
            'title': k,
            'value': v
        })
    return result


def getBarAnimal():
    dataList = getAniamlInfo()
    categoryDic = {}
    for data in dataList:
        if categoryDic.get(data.title, -1) == -1:
            categoryDic[data.title] = 1
        else:
            categoryDic[data.title] += 1
    xData = list(categoryDic.keys())
    yData = list(categoryDic.values())
    return xData, yData


def HomeFoundPage():
    categoryResult = getAllCategoryList()
    maxType = len(categoryResult)
    titleResult = getAllTitleList()
    maxTitle = len(titleResult)
    aniList = getAniamlInfo()
    nameList = [item.title for item in aniList]
    counts = Counter(nameList)

    mostName = counts.most_common(1)[0][0]
    return maxType, maxTitle, mostName


def changePassword(passwordInfo, userInfo):
    oldPassword = passwordInfo['oldPassword']
    newPassword = passwordInfo['newPassword']
    checkPassword = passwordInfo['checkPassword']

    user = User.objects.get(username=userInfo.username)
    if user.password != oldPassword:
        return '密码不正确，请重新输入'
    else:
        if newPassword != checkPassword:
            return '两次密码输入不一致'
        else:
            user.password = newPassword
            user.save()


def changeSelInfo(newInfo, FileInfo, username):
    user = User.objects.get(username=username)
    user.textarea = newInfo['info']
    try:
        # if FileInfo['avatar'] != None:
        user.avatar = FileInfo['avatar']
    except:
        pass

    user.save()




def getUserHistory(userInfo):
    # 获取所有历史记录
    users = getAllHistory(userInfo)
    data = {}

    # 统计每个 aniTitle 出现的次数
    for u in users:
        if data.get(str(u.aniTitle), -1) == -1:
            data[str(u.aniTitle)] = 1
        else:
            data[str(u.aniTitle)] += 1

    # 构造结果列表
    result = []
    for k, v in data.items():
        result.append({
            'name': k,
            'value': v
        })

    # 对 data 进行排序
    sortType = list(sorted(data.items(), key=lambda x: x[1], reverse=True))

    # 检查 sortType 是否为空，防止 IndexError
    if sortType:
        maxPreType = sortType[0][0]
    else:
        maxPreType = None  # 或者其他默认值，视你的逻辑而定

    return result, maxPreType
