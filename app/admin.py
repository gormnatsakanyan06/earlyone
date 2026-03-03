from django.contrib import admin

from .models import *

#Komunal

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ["type"]


@admin.register(ServiceBranch)  
class ServiceBranchAdmin(admin.ModelAdmin):
    list_display = ["service", "name", "city", "branchCode", "address", "phone"]  


@admin.register(ServiceAction)
class ServiceActionAdmin(admin.ModelAdmin):
    list_display = ["service", "branch", "created_at", "actiontype"]


#Telecom    

@admin.register(Telecom)
class TelecomAdmin(admin.ModelAdmin):
    list_display = ["telecom"]

@admin.register(TelecomBranch)
class TelecomBranchService(admin.ModelAdmin):
    list_display = ["telecom","city", "address", "branchCode", "phone"]    

@admin.register(TelecomAction)
class TelecomActionAdmin(admin.ModelAdmin):
    list_display = ["telecom", "branch", "created_at", "telecomaction"]


#Petakan

@admin.register(Government)
class GovernmentAdmin(admin.ModelAdmin):
    list_display = ["government"]

@admin.register(GovernmentBranch)    
class GovernmentBranchAdmin(admin.ModelAdmin):
    list_display = ["government", "city", "address", "branchCode", "phone"]

@admin.register(GovernmentAction)
class GovernmentActionAdmin(admin.ModelAdmin):
    list_display = ["government", "branch", "created_at", "governmentaction"]    