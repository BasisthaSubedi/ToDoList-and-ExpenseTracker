from django.shortcuts import render, redirect
from .models import Expense

def home(request):
    if request.method == "POST":
        title = request.POST.get("title")
        amount = request.POST.get("amount")
        Expense.objects.create(title=title, amount=amount)
        return redirect('expenses-home')

    expenses = Expense.objects.all()
    return render(request, "expenses/home.html", {"expenses": expenses})

