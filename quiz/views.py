from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

from .models import Question, Result


# HOME PAGE
def home(request):
    return render(request, 'home.html')


# DASHBOARD PAGE
def dashboard(request):
    return render(request, 'dashboard.html')


# QUIZ PAGE
def quiz_page(request):

    questions = Question.objects.all()

    if request.method == "POST":

        score = 0

        for q in questions:
            selected_answer = request.POST.get(str(q.id))

            if selected_answer == q.answer:
                score += 1

        if request.user.is_authenticated:
            Result.objects.create(
                user=request.user,
                score=score,
                total_questions=questions.count()
            )

        return render(request, 'result.html', {
            'score': score,
            'total': questions.count()
        })

    return render(request, 'quiz.html', {
        'questions': questions
    })


# REGISTER
def register(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'Username already exists'
            })

        user = User.objects.create_user(
            username=username,
            password=password
        )

        user.save()

        return redirect('/login/')

    return render(request, 'register.html')


# LOGIN
def login_user(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('/dashboard/')

        return render(request, 'login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'login.html')


# LOGOUT
def logout_user(request):

    logout(request)

    return redirect('/')