from django.shortcuts import render
from .models import Student, StandardFees
from reportlab.pdfgen import canvas
from django.http import HttpResponse


def home(request):
    return render(request, 'home.html')


def students_list(request):
    students = Student.objects.all()
    return render(request, 'students_list.html', {'students': students})


def student_dashboard(request, id):
    student = Student.objects.get(id=id)
    return render(request, 'student_dashboard.html', {'student': student})


def dashboard(request):
    students = Student.objects.all()

    total_students = students.count()
    total_fees = sum(s.total_fees for s in students)
    total_paid = sum(s.paid_fees for s in students)
    total_balance = total_fees - total_paid

    return render(request, 'dashboard.html', {
        'total_students': total_students,
        'total_fees': total_fees,
        'total_paid': total_paid,
        'total_balance': total_balance
    })



def fees_view(request):
    data = StandardFees.objects.all()
    return render(request, 'fees.html', {'data': data})

def generate_pdf(request, id):
    student = Student.objects.get(id=id)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{student.name}_receipt.pdf"'

    p = canvas.Canvas(response)

    p.setFont("Helvetica", 14)

    # Title
    p.drawString(200, 800, "School Fee Receipt")

    # Student Details
    p.drawString(50, 750, f"Name: {student.name}")
    p.drawString(50, 730, f"Standard: {student.standard}")
    p.drawString(50, 710, f"Total Fees: {student.total_fees}")
    p.drawString(50, 690, f"Paid: {student.paid_fees}")
    p.drawString(50, 670, f"Balance: {student.balance_fees}")

    # Message
    if student.balance_fees == 0:
        p.drawString(50, 630, "Status: Fees Fully Paid ✅")
    else:
        p.drawString(50, 630, f"Pending Amount: {student.balance_fees} ⚠")

    p.save()
    return response

def payment_page(request, id):
    student = Student.objects.get(id=id)

    return render(request, 'payment.html', {
        'student': student
    })