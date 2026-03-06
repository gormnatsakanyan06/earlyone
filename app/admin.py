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



#banks


@admin.register(Bank)
class BankAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'code', 'created_at']
    search_fields = ['name', 'code']
    list_filter = ['created_at']



@admin.register(BankBranch)
class BankBranchAdmin(admin.ModelAdmin):
    list_display = ['id', 'address', 'branch_code', 'bank', 'city', 'is_active']
    search_fields = [ 'branch_code', 'city']
    list_filter = ['bank', 'is_active']   


@admin.register(BankAction)
class BankActionsAdmin(admin.ModelAdmin):
    list_display = ['id', 'branch', 'action', 'created_at']
    search_fields = ['action', ]
    list_filter = ['branch', 'created_at']