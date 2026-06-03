                                                                    #  1 SQL  join mavzusi
# I nner join  bu (1,1) (1,2) bilan beriladi  
# left join  bu id boyicha boglab chiqadi ish yoq bolsa qolgan ishchi;lar ga none yoki null qiymati beradi 
# right join bu ish choyi bor largsa none yki null beradi va bosh ish choylarini royhatini chiqarib beradi
 

                                                                    #  2 malimotlarni boshqarish
# SUM - hama malimmotlrni qiymati
# AVG - hama malimotlarni orta qiymati
# MIN - hama malimotlarni eng kichik qoymati
# MAX- hama malimotlarni hama qiymatlari
# CAOUNT- hama malimotlarni id lari
# IN - hama malimot larni id lari
# NOT IN 
                                                                    #   3 SQL va Python bilan ishlash 
# cros- bu 3ta bola va 2ta ustoz bolsa ularni hamsi ga 2ta ustoz ga qoshiladi va chami 6ta id boladi qanchalik kop oquvchi va ustoz bolsa hamasini boglab chiqadi
# union - bu 2ta table bolsa amo ikilasi ham bosqa table d bolsa ularni boglab beradi
# curser.execute("SELECT mijozlar.name , avtolar.madel FROM navbat JOIN mijozlar ON mijozlar.id=navabt.mijoz_id JOIN avtolar ON avtolar.id= navbat.madel_id ")``


                                                                    #  4 data base va djangho
# DATA TYPE
# ORM
#  1-CHAR FIELD - QISQA M,ACTIONS
# 2-TEXT FIELD - UZUN MATN 
# 3-INTEGER FIELD-BUTUN SONLI 
# 4-FLOAT FIELD - KASR
# 5 -decimol faild - pul
# 6 -boolonfield-true/false
# 7-datatimefield-sana+vaqt
# 8-image faild-rasm

                                                                            # VA U QANDAY YOZILISHI
# from django.db import models

# class Product(models.Model):
#     name = models.CharField(max_length=100)          
#     description = models.TextField()                 
#     quantity = models.IntegerField()                 
#     weight = models.FloatField()                     
#     price = models.DecimalField(max_digits=10, decimal_places=2)  
#     is_available = models.BooleanField(default=True) 
#     created_at = models.DateTimeField(auto_now_add=True) 
#     image = models.ImageField(upload_to='products/') 
                                                                        # JANGO KMIRISH
# VEP-FREYMVORK NIMA 

# TAYYOR VOSIATALAR

# DASTURVCHIULARGA VEB-ILOVALAR TEZ VA OSON YARTISHLAR YORDAM BERADIGAN FUNKSALAR TOPLAMI

# KOD SODALIGI

# KOD YUOZISHNI SODDALASHTIRADI XAFSIZLIKMI OSHIRADI RIVOJLANISHNI VAQTINI SESIZARLI QISQARTIRADI

# LOYHA ASOSIO

# TAKROLONUVCHI KODMI YOZISHNI OLDINI OLADI VA LOYHALARNI UCHUN MUSTAHKAM ASOS BOLIB XIZMAT QILADI

# BATAREYALAR BILAN BIRGA
# 
# ORM ADMIN PANEL AUTENLIFANKSIYA-BARCHASI ORNATILGAN 

# KENGAYTMalar xafsizlik lar 

# CSRF,XSS,SQL INJECTION KABI XAFSIZLIK QARSHI ORNATILGAN HJIMOYA

# DJANGO KAMCHILIKLARI

# ORGANISH QIYIN-KO'P KONTSEPTRIYA VA KOMPANYETLAR

# MONALIT TUZULISHI-KOMPANYETLAR MAHKAM BOGLANISH MOSSLASHUVCHANLIK KAM 

# KICHKINA LOYHALAR UCHUN ORIQCHA ODDIY SAYITLAR UCHUN MURTAKAB

# URL MURABKKABLIGI- BAZAN URL TUZULISHI QIYINROQ

                                                #   django  MALIMOT LAR BAZASI 
# 1- VETUAL MUHIT YARATILINADI
# python -m venv venv
# 2-venv ni activate qilamiz
# venv\Scripts\activate
# 3-django ni ornatib olamiz va django-admin --version bilan korib olamiz
# pip install django
# 4-projext yaratib olamiz
# django-admin startproject config .
# 5-app yaratib olamiz
# python manage.py startapp salon




                                                
                                                