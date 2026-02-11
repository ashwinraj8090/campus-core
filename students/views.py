
from django.http import HttpResponse
from django.shortcuts import redirect, render
from .forms import StudentForm
from .models import Student
from django.contrib.auth.decorators import login_required

def student_list(request):
   data = Student.objects.all()
   return render(request,'students/studentlist.html',{'data': data,"count": len(data)})


def student_form(request):
   if request.method=="GET":
      form = StudentForm()
      return render(request,'students/student_form.html',{'form': form})
   else:
      form=StudentForm(request.POST)#filled form data is stored in form variable
      if form.is_valid():#checking if form is valid or not
         form.save()  #make changes to the database
      return redirect("studentlist")
   

def student_delete(request,sid):
   record = Student.objects.get(id=sid)
   record.delete()  
   return redirect('studentlist')

@login_required
def student_update(request,sid):
   record = Student.objects.get(id=sid)
   if request.method == "GET":
       form = StudentForm(instance=record) #FILLED FORM WITH SELECTED STUDENT RECORD
       return render(request,'students/update_form.html',{'form':form})
   else:
       form = StudentForm(request.POST, instance=record) #FILLED FORM WITH SELECTED STUDENT RECORD AND NEW DATA
       if form.is_valid():
           form.save() #UPDATING THE DATABASE WITH NEW DATA
       return redirect('studentlist')
