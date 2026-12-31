from django.shortcuts import render , redirect , get_object_or_404
from .models import Expense

def home(request):
    if request.method=='POST':
        title=request.POST.get('title')
        amount=request.POST.get('amount')
        category=request.POST.get('category')
        title=title.strip()
        if title!='':
            Expense.objects.create(title=title , amount=amount , category=category)
        return redirect('home')
    expense=Expense.objects.all()
    q=request.GET.get('q')
    if q:
        expense=Expense.objects.filter(category=q)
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
    expense=get_object_or_404(Expense , id=expense_id)
    if request.method=='POST':
        title=request.POST.get('title')
        amount=request.POST.get('amount')
        category=request.POST.get('category')
        expense.amount=amount
        expense.category=category
        title=title.strip()
        if title!='':
            expense.title=title
        expense.save()
        return redirect('home')
    return render(request,'kharj/edit.html' , {'i':expense})

# Create your views here.
