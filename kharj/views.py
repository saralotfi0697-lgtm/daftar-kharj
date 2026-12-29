from django.shortcuts import render , redirect , get_list_or_404
from .models import Expense

def home(request):
    expense=Expense.objects.all()
    total=0
    for i in expense:
        total+=i.amount
    return render(request ,'kharj/home.html' , {'expense':expense , 'count':len(expense) , 'total':total})

# Create your views here.
