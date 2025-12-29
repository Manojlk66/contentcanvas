from django.shortcuts import render,HttpResponse,redirect
from base.models import Category,Artical
from base.forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth
from django.contrib.auth.decorators import login_required


def home(request):
    context={
        'catagories':Category.objects.all(),
        'articals':Artical.objects.filter(status='puplished',is_treanding=True).order_by('-updated_at'),
        'articals1':Artical.objects.filter(status='puplished',is_treanding=False)
    }
    return render(request,'home.html',context)

def category_article(request,i):
    key=Category.objects.get(category_name=i)
    
    data={
        'catagories':Category.objects.all(),
        'category':Artical.objects.filter(Category=key.id),
        'category_name':key.category_name
    }
    return render(request,'category.html',data)

@login_required(login_url='login page')
def single_article(request,slug):
    data={
        'singleArticle':Artical.objects.get(slug=slug)
    }
    return render(request,'singleArticle.html',data)


def Register(request):
    if request.method=='POST':
        form=RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login page')
        else:
            return render(request,'register.html',{'form':form})
    form={
        'form':RegistrationForm()
    }
    return render(request,'register.html',form)

def user_login(request):
    if request.method=='POST':
        form=AuthenticationForm(request,request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=auth.authenticate(username=username,password=password)
            if user is not None:
                auth.login(request,user)
                return redirect('home')
        else:
            return render(request,'login.html',{'form':form})
    
    form=AuthenticationForm()

    return render(request,'login.html',{"form":form})


def user_logout(request):
    auth.logout(request)
    return redirect('home')