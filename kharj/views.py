from django.shortcuts import render , redirect , get_list_or_404
from .models import Expense

def home(request):
    if request.method=='POST':
        title=request.POST.get('title')
        amount=request.POST.get('amount')
        title=title.strip()
        if title!='':
            Expense.objects.create(title=title , amount=amount)
        return redirect('home')
    expense=Expense.objects.all()
    total=0
    for i in expense:
        total+=i.amount
    return render(request ,'kharj/home.html' , {'expense':expense , 'count':len(expense) , 'total':total})

# Create your views here.
