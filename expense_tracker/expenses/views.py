from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Expense, Category

@login_required
def dashboard(request):
    expenses = Expense.objects.filter(user=request.user)
    total = sum(exp.amount for exp in expenses)
    return render(request, 'dashboard.html', {
        'expenses': expenses,
        'total': total
    })


@login_required
def add_expense(request):
    categories = Category.objects.all()

    if request.method == 'POST':
        Expense.objects.create(
            user=request.user,
            category_id=request.POST['category'],
            amount=request.POST['amount'],
            description=request.POST['description'],
            date=request.POST['date']
        )
        return redirect('dashboard')

    return render(request, 'add_expense.html', {'categories': categories})

@login_required
def delete_expense(request, id):
    expense = Expense.objects.get(id=id, user=request.user)
    expense.delete()
    return redirect('dashboard')

