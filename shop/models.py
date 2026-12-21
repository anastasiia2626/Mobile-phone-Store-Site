# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Brand(models.Model):
    brand_id = models.IntegerField(primary_key=True)
    brand_name = models.CharField(db_column='Brand_name', max_length=15)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'brand'


class Customer(models.Model):
    customer_id = models.IntegerField(primary_key=True)
    full_name = models.CharField(db_column='Full_name', max_length=45)  # Field name made lowercase.
    phone_number = models.CharField(db_column='Phone_number', max_length=13)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=25)  # Field name made lowercase.
    birth_day = models.DateField(db_column='Birth_day')  # Field name made lowercase.
    acc_password = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'customer'


class Mobilephone(models.Model):
    phone_id = models.IntegerField(primary_key=True)
    model = models.CharField(db_column='Model', max_length=30, blank=True, null=True)  # Field name made lowercase.
    color = models.CharField(db_column='Color', max_length=20)  # Field name made lowercase.
    price = models.DecimalField(db_column='Price', max_digits=11, decimal_places=2)  # Field name made lowercase.
    store = models.ForeignKey('Store', models.DO_NOTHING)
    brand = models.ForeignKey(Brand, models.DO_NOTHING)
    img_url = models.CharField(max_length=255, blank=True, null=True)
    os = models.CharField(max_length=25, blank=True, null=True)
    ram = models.IntegerField(blank=True, null=True)
    phone_storage = models.IntegerField(blank=True, null=True)
    battery = models.IntegerField(blank=True, null=True)
    screen = models.FloatField(blank=True, null=True)
    processor = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'mobilephone'


class Receipt(models.Model):
    receipt_id = models.AutoField(primary_key=True)
    date = models.DateField(db_column='Date')  # Field name made lowercase.
    total = models.DecimalField(db_column='Total', max_digits=11, decimal_places=2)  # Field name made lowercase.
    customer = models.ForeignKey(Customer, models.DO_NOTHING)
    staff = models.ForeignKey('Staff', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'receipt'


class ReceiptItems(models.Model):
    receipt = models.ForeignKey(Receipt, models.DO_NOTHING)
    mobilephone = models.ForeignKey(Mobilephone, models.DO_NOTHING)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'receipt_items'


class Staff(models.Model):
    staff_id = models.IntegerField(primary_key=True)
    full_name = models.CharField(db_column='Full_name', max_length=45)  # Field name made lowercase.
    position = models.CharField(db_column='Position', max_length=25)  # Field name made lowercase.
    salary = models.DecimalField(db_column='Salary', max_digits=11, decimal_places=2)  # Field name made lowercase.
    store_id = models.IntegerField()
    img_url = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'staff'


class Store(models.Model):
    store_id = models.IntegerField(primary_key=True)
    street = models.CharField(db_column='Street', max_length=25)  # Field name made lowercase.
    house_number = models.IntegerField(db_column='House_number')  # Field name made lowercase.
    city = models.CharField(db_column='City', max_length=25)  # Field name made lowercase.
    open_time = models.TimeField(blank=True, null=True)
    close_time = models.TimeField(blank=True, null=True)
    img_url = models.CharField(max_length=255, blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'store'
