from django.contrib import admin
from aniApp.models import *

# Register your models here.
admin.site.site_header = '动物识别管理系统'
admin.site.site_title = '动物识别管理系统'


class animalInfoManager(admin.ModelAdmin):
    list_display = ["id", "title", "category", "effect", "img", "creatTime"]
    list_display_links = ["id"]
    list_filter = ["category"]
    search_fields = ["title"]
    list_editable = ["effect"]
    readonly_fields = ["id"]
    list_per_page = 10
    data_hierarchy = "createTime"


admin.site.register(animalInfo, animalInfoManager)


class UserManager(admin.ModelAdmin):
    list_display = ["id", "username", "password", "avatar", "address", "textarea", "creatTime"]
    list_display_links = ["id"]
    search_fields = ["username"]
    list_editable = ["textarea"]
    readonly_fields = ["id"]
    list_per_page = 10
    data_hierarchy = "createTime"


admin.site.register(User, UserManager)


class HistoryManager(admin.ModelAdmin):
    list_display = ["id", "user", "aniTitle", "createTime"]
    list_display_links = ["id"]
    search_fields = ["aniTitle"]
    list_editable = ["aniTitle"]
    readonly_fields = ["id"]
    list_per_page = 10
    data_hierarchy = "createTime"


admin.site.register(History, HistoryManager)


class CommentManager(admin.ModelAdmin):
    list_display = ["id", "animal", "user", "content", "createTime"]
    list_display_links = ["id"]
    search_fields = ["animal"]
    list_editable = ["content"]
    readonly_fields = ["id"]
    list_per_page = 10
    data_hierarchy = "createTime"


admin.site.register(Comment, CommentManager)