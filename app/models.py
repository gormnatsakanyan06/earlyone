from django.db import models

# Service

class Service(models.Model):
    SERVICE_TYPES = [
        ("water", "Ջրի սպասարկում"),
        ("energy", "Հոսանքի սպասարկում"),
        ("gas", "Գազի սպասարկում")
    ]

    type = models.CharField(max_length=20, choices=SERVICE_TYPES, unique=True)

    def __str__(self):
        return self.get_type_display()

class ServiceBranch(models.Model):
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name="branches",
        null=True,
        blank=True
    )   
    name = models.CharField(max_length=80)
    city = models.CharField(max_length=80, null=True)
    branchCode = models.IntegerField(unique=True, null=True)
    address = models.CharField(max_length=80, unique=True)
    phone = models.CharField(max_length=80, unique=True, null=True)


    def __str__(self):
        return f"{self.name} | {self.address}"
    


class ServiceAction(models.Model):
    ACTION_TYPES = [
        ("Jrachapi poxarinum", "Ջրաչափի փոխարինում, տեղադրում"),
        ("Avartakan akti hastatum", "Ավարտական ակտի հաստատում"),
        ("Hashvichi poxarinum", "Հաշվիչի փոխարինում / տեղակայում"),
        ("Hzorutyan poxarinum", "Հզորության փոխարինում"),
        ("Gazi sarqi poxarinum", "Գազի սարքի փոխարինում, տեղադրում"),
    ]

    actiontype = models.CharField(max_length=100, choices=ACTION_TYPES, unique=True, null=True)

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name="actions",
        null=True,
        blank=True
    )

    branch = models.ForeignKey(
        ServiceBranch,
        on_delete=models.CASCADE,
        related_name="actions",
        null=True
    )
    
    created_at = models.DateTimeField(auto_now_add=True, null=True)


    def __str__(self):
        return f"{self.service.get_type_display()} | {self.branch.name} | {self.branch.address} | {self.actiontype}"

#Telecom        


class Telecom(models.Model):
    TELECOM_TYPES = [
        ("viva", "Վիվասել"),
        ("team", "Թիմ"),
        ("ucom", "Յուքոմ")
    ]        
    telecom = models.CharField(max_length=30, choices=TELECOM_TYPES, unique=True)

    def __str__(self):
        return self.get_telecom_display()
    
class TelecomBranch(models.Model):
    telecom = models.ForeignKey(
        Telecom,
        on_delete=models.CASCADE,
        related_name="branches",
        null=True,
        blank=True
    )   
    city = models.CharField(max_length=80)
    address = models.CharField(max_length=80, unique=True)
    branchCode = models.CharField(max_length=80, unique=True, null=True)
    phone = models.CharField(max_length=100, unique=True, null=True)
   

    def __str__(self):
        return f"{self.telecom} | {self.address}"
    

class TelecomAction(models.Model):
    ACTION_TYPES = [
        ("bajanord", "Դառնալ բաժանորդ"),
        ("vcharum", "Վճարումներ"),
        ("aqsesuar", "Հեռախոսների, աքսեսուարների և սարքավորումների ձեռքբերում"),
        ("xorhrdatvutyun", "Խորհրդատվություն և աջակցում")
    ]        
    telecomaction = models.CharField(max_length=30, choices=ACTION_TYPES, unique=True, null=True)

    telecom = models.ForeignKey(
        Telecom,
        on_delete=models.CASCADE,
        related_name="actions"
    )

    branch = models.ForeignKey(
        TelecomBranch,
        on_delete=models.CASCADE,
        related_name="actions",
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True, null=True)


    def __str__(self):
        return f"{self.telecom.get_telecom_display()} | {self.branch.address} | {self.get_telecomaction_display()}"


  
# Government   


class Government(models.Model):
    GOVERNMENT_TYPES = [
        ("ngn", "Հաշվառման-քննական ստորաբաժանումներ(ՆԳՆ)"),
        ("arxiv", "Հայաստանի ազգային արխիվ"),
        ("kadastr", "Կադաստրի կոմիտե")
    ]

    government = models.CharField(max_length=20, choices=GOVERNMENT_TYPES, unique=True)

    def __str__(self):
        return self.get_government_display()

class GovernmentBranch(models.Model):
    government = models.ForeignKey(
        Government,
        on_delete=models.CASCADE,
        related_name="branches",
    ) 
    city = models.CharField(max_length=80)
    address = models.CharField(max_length=80, unique=True)
    branchCode = models.CharField(max_length=80, unique=True, null=True)
    phone = models.CharField(max_length=100, unique=True, null=True)   

    def __str__(self):
        return f"{self.government} | {self.address}"


class GovernmentAction(models.Model):
    ACTION_TYPES = [
        ("tesakan", "Վարորդական վկայական ստանալու տեսական քննություն"),
        ("gorcnakan", "Վարորդական վկայական ստանալու գործնական քննություն"),
        ("dimumH", "Դիմումի հանձնում"),
        ("dimumS", "Դիմումի ստացում"),
        ("pastatuxt", "Ստանալ փաստաթուղթ")
    ]     

    governmentaction = models.CharField(max_length=30, choices=ACTION_TYPES, unique=True, null=True)

    government = models.ForeignKey(
        Government,
        on_delete=models.CASCADE,
        related_name="actions",
    ) 
    branch = models.ForeignKey(
        GovernmentBranch,
        on_delete=models.CASCADE,
        related_name="actions",
    ) 
    def __str__(self):
        return f"{self.government.get_government_display()} | {self.branch.address} | {self.get_governmentaction_display()}"

    created_at = models.DateTimeField(auto_now_add=True)





# Bank


class Bank(models.Model):
    name = models.CharField(max_length=80)
    code = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class BankBranch(models.Model):

    bank= models.ForeignKey(
        Bank,
        on_delete= models.CASCADE,
        related_name="branches"
    )

    

    branch_code= models.CharField(max_length=50, unique=True)
    address= models.CharField(max_length=250)
    city= models.CharField(max_length=50)
    phone= models.CharField(max_length=25)
    is_active= models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.address
    

class BankAction(models.Model):

    bank = models.ForeignKey(
        Bank,
        on_delete=models.CASCADE,
        related_name="actions"
    )
    
    branch = models.ForeignKey(
        BankBranch,
        on_delete=models.CASCADE,
        related_name="actions"
    )
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name