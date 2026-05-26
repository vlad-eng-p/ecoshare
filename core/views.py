from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib.auth import authenticate, login
from django.contrib import messages

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            # Salvăm utilizatorul în baza de date MySQL
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])  # Criptăm parola (Securitate)
            user.save()
            return redirect('login')  # Redirecționăm la login după succes
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)  # Verifică datele [cite: 41]

        if user is not None:
            login(request, user)  # Creează sesiunea de membru [cite: 44]
            return redirect('home')  # Îl trimitem la pagina principală
        else:
            messages.error(request, "Username sau parolă incorectă!")  # [cite: 42]

    return render(request, 'login.html')


def home_view(request):
    # 1. Găsim ID-urile obiectelor care sunt deja împrumutate în acest moment
    busy_resource_ids = Loan.objects.filter(status='ACCEPTED').values_list('resource_id', flat=True)

    # 2. Pe hartă trimitem doar obiectele active ȘI care NU se află în lista de mai sus
    resources = Resource.objects.filter(is_active=True).exclude(id__in=busy_resource_ids)

    return render(request, 'home.html', {'resources': resources})

from django.contrib.auth.decorators import login_required
from .forms import ResourceForm # Verifică să fie ambele aici
from .models import Resource

@login_required # Doar membrii logați pot accesa această pagină
def add_resource_view(request):
    if request.method == 'POST':
        form = ResourceForm(request.POST, request.FILES) # request.FILES e crucial pentru poze!
        if form.is_valid():
            resource = form.save(commit=False)
            resource.owner = request.user # Setăm automat proprietarul obiectului
            resource.save()
            return redirect('home')
    else:
        form = ResourceForm()
    return render(request, 'add_resource.html', {'form': form})

from .forms import LoanForm

@login_required
def request_loan_view(request, pk):
    resource = Resource.objects.get(pk=pk)

    if resource.owner == request.user:
        messages.error(request, "Nu poți solicita propriul tău obiect!")
        return redirect('home')

    if request.method == 'POST':
        form = LoanForm(request.POST)
        if form.is_valid():
            loan = form.save(commit=False)
            loan.resource = resource
            loan.requester = request.user
            loan.status = 'PENDING'
            loan.save()
            messages.success(request, "Cererea ta a fost trimisă!")
            return redirect('dashboard')  # Schimbă din 'home' în 'dashboard'
    else:
        form = LoanForm()
    return render(request, 'request_loan.html', {'form': form, 'resource': resource})

from .models import Loan

@login_required
def dashboard_view(request):
    # Cereri pe care alții le-au trimis pentru obiectele MELE
    incoming_loans = Loan.objects.filter(resource__owner=request.user).order_by('-id')

    # Cereri pe care EU le-am trimis către alții
    outgoing_loans = Loan.objects.filter(requester=request.user).order_by('-id')

    return render(request, 'dashboard.html', {
        'incoming': incoming_loans,
        'outgoing': outgoing_loans
    })


@login_required
def manage_loan_view(request, pk, action):
    loan = Loan.objects.get(pk=pk)

    # Verificăm dacă cel care apasă butonul este chiar proprietarul obiectului
    if loan.resource.owner == request.user:
        if action == 'accept':
            loan.status = 'ACCEPTED'
        elif action == 'reject':
            loan.status = 'REJECTED'
        loan.save()
        messages.success(request, f"Cererea a fost {loan.status.lower()}ă!")

    return redirect('dashboard')


from django.shortcuts import get_object_or_404


@login_required
def manage_loan_view(request, pk, action):
    # get_object_or_404 previne erorile dacă ID-ul nu există
    loan = get_object_or_404(Loan, pk=pk)

    if loan.resource.owner == request.user:
        if action == 'accept':
            loan.status = 'ACCEPTED'
            messages.success(request, "Cererea a fost acceptată!")
        elif action == 'reject':
            loan.status = 'REJECTED'
            messages.error(request, "Cererea a fost respinsă.")

        loan.save()
    else:
        # Mesaj de eroare dacă altcineva încearcă să modifice cererea
        messages.error(request, "Nu ai permisiunea să gestionezi această cerere.")

    return redirect('dashboard')

from .forms import ReviewForm

@login_required
def complete_loan_view(request, pk):
    loan = Loan.objects.get(pk=pk)

    # Doar cel care a cerut obiectul poate lăsa recenzia
    if loan.requester == request.user:
        if request.method == 'POST':
            form = ReviewForm(request.POST)
            if form.is_valid():
                review = form.save(commit=False)
                review.loan = loan
                review.save()

                # Schimbăm statusul împrumutului în MySQL
                loan.status = 'RETURNED'
                loan.save()
                return redirect('dashboard')
        else:
            form = ReviewForm()
        return render(request, 'add_review.html', {'form': form, 'loan': loan})
    return redirect('dashboard')

@login_required
def delete_resource_view(request, pk):
    resource = get_object_or_404(Resource, pk=pk)
    if resource.owner == request.user:
        resource.delete()
        messages.success(request, "Obiectul a fost eliminat cu succes!")
    else:
        messages.error(request, "Nu ai permisiunea să ștergi acest obiect.")

    return redirect('my_resources')

@login_required
def my_resources_view(request):
    resources = Resource.objects.filter(owner=request.user)
    return render(request, 'my_resources.html', {'resources': resources})

from django.contrib.auth import logout # <--- Asigură-te că ai acest import sus!

def logout_view(request):
    logout(request) # Șterge sesiunea utilizatorului
    messages.success(request, "Te-ai delogat cu succes!")
    return redirect('login') # Îl trimitem înapoi la pagina de login