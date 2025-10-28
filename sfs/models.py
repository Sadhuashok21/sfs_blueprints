# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AllUsers(models.Model):
    name = models.CharField(max_length=500)
    email = models.CharField(max_length=100)
    password = models.CharField(max_length=35)
    user_id = models.CharField(max_length=30)
    profile = models.CharField(max_length=2000)
    user_type = models.CharField(max_length=5)
    platform = models.CharField(max_length=10)
    platform_name = models.CharField(max_length=50)
    type = models.CharField(max_length=10)
    status = models.CharField(max_length=20)
    time = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'all_users'


class Allerrors(models.Model):
    error_count = models.IntegerField()
    error_id = models.CharField(max_length=300)
    error_msg = models.CharField(max_length=250)
    user_id = models.CharField(max_length=35)
    ip = models.CharField(max_length=50)
    platform = models.CharField(max_length=10)
    platform_name = models.CharField(max_length=20)
    time = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'allerrors'



class BlueCat(models.Model):
    blueprint_category = models.CharField(max_length=20)
    blueprint_name = models.CharField(max_length=35)
    blueprint_img = models.CharField(max_length=30)
    blueprint_para = models.CharField(max_length=400)
    status = models.CharField(max_length=11)
    category_id = models.CharField(max_length=25)
    time = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'sfs_bp_cat'


class BpPlaDlv(models.Model):
    ip = models.CharField(max_length=50)
    bp_pla_id = models.CharField(max_length=35)
    download_type = models.CharField(max_length=10)
    user_id = models.CharField(max_length=35)
    type = models.CharField(max_length=10)
    platform = models.CharField(max_length=10)
    platform_name = models.CharField(max_length=50)
    time = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'sfs_bp_pla_dlv'


class Comment(models.Model):
    user_id = models.CharField(max_length=40)
    blueprint_id = models.CharField(max_length=40)
    comment = models.CharField(max_length=5000)
    status = models.CharField(max_length=15)
    time = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'sfs_comment'



class Plawor(models.Model):
    name = models.CharField(max_length=100, db_collation='latin1_swedish_ci')
    image = models.CharField(max_length=100, db_collation='latin1_swedish_ci')
    views = models.IntegerField()
    downloads = models.IntegerField()
    blike = models.IntegerField()
    fviews = models.IntegerField()
    flikes = models.IntegerField()
    fdownloads = models.IntegerField()
    comments = models.IntegerField()
    share = models.IntegerField()
    zipfiles = models.CharField(max_length=250, db_collation='latin1_swedish_ci')
    status = models.CharField(max_length=11, db_collation='latin1_swedish_ci')
    time = models.DateTimeField()
    planet_id = models.CharField(max_length=100, db_collation='latin1_swedish_ci')
    user_id = models.CharField(max_length=100, db_collation='latin1_swedish_ci')

    class Meta:
        managed = False
        db_table = 'plawor'

class Table1(models.Model):
    name = models.CharField(max_length=100)
    image = models.CharField(max_length=100)
    views = models.IntegerField()
    downloads = models.IntegerField()
    blike = models.IntegerField()
    likes = models.IntegerField()
    dislike = models.IntegerField()
    fviews = models.IntegerField()
    flikes = models.IntegerField()
    fdownloads = models.IntegerField()
    comments = models.IntegerField()
    share = models.IntegerField()
    zipfiles = models.CharField(max_length=250)
    sfs_link = models.CharField(max_length=150)
    category = models.CharField(max_length=30)
    preview1 = models.CharField(max_length=40)
    preview2 = models.CharField(max_length=40)
    preview3 = models.CharField(max_length=40)
    type=models.CharField(max_length=20)
    bp_id = models.CharField(max_length=25)
    user_id = models.CharField(max_length=25)
    status = models.CharField(max_length=12)
    time = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'sfs_bp'


class TotalActivity(models.Model):
    ip = models.CharField(max_length=50)
    count = models.IntegerField()
    user_id = models.CharField(max_length=35)
    activity_id = models.CharField(max_length=500)
    platform = models.CharField(max_length=10)
    platform_name = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    country_code = models.CharField(max_length=10)
    region = models.CharField(max_length=50)
    region_name = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    pincode = models.IntegerField()
    lat = models.FloatField()
    lon = models.FloatField()
    timezone = models.CharField(max_length=50)
    isp = models.CharField(max_length=50)
    org = models.CharField(max_length=100)
    org_as = models.CharField(max_length=150)
    time = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'total_activity'



class Users(models.Model):
    fullname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    date = models.DateField()
    asmail = models.CharField(max_length=60)
    password = models.CharField(max_length=35)
    email = models.CharField(max_length=100)
    phonenumber = models.CharField(max_length=50)
    photo = models.CharField(max_length=250)
    gender = models.CharField(max_length=30)
    bgimage = models.CharField(max_length=1000)
    fontcolor = models.CharField(max_length=100)
    usertype = models.CharField(max_length=5)
    status = models.CharField(max_length=10)
    profile = models.CharField(max_length=150)
    user_id = models.CharField(max_length=100)
    asmail_id = models.CharField(max_length=50)
    time = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'users'
