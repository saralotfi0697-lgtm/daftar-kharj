from django.shortcuts import render , redirect , get_object_or_404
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

def delete(request,expense_id):
    if request.method=='POST':
        expense=get_object_or_404(Expense , id=expense_id)
        expense.delete()
    return redirect('home')

def edit(request,expense_id):
    if request.method=='POST':
        title=get_object_or_404(Expense , id=expense_id)
        amount=get_object_or_404(Expense , id=expense_id)
        Expense.amount=amount
        title=title.strip()
        if title!='':
            Expense.title=title
            Expense.save()
        else:
            Expense.save()



# Create your views here.
