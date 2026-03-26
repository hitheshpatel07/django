from django.shortcuts import render
from .models import Student

def home(request):
    if request.method == "POST":
        usn = request.POST.get('usn', '')
        name = request.POST.get('name', '')
        sub = request.POST.get('subject', '')
        marks = request.POST.get('marks', '')

        if usn and name and sub and marks:
            Student.objects.create(
                usn=usn, name=name,
                subject_code=sub, cie_marks=int(marks)
            )

    return render(request, "form.html")

def low(request):
    data = Student.objects.filter(cie_marks__lt=20)
    return render(request, "result.html", {"data": data})
