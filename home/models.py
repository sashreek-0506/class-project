from django.db import models

# Create your models here.
#this file is to create the tables in sqlite3 using django 
#this is there to create the table in the form of rdbms in the django
# class Student(models.Model):
#     name = models.CharField(max_length=100)
#     age = models.IntegerField()
#     marks = models.FloatField()

#     def __str__(self):
#         return self.name

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    marks = models.FloatField()

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Marks: {self.marks}"